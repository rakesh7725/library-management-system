"""Flask frontend/backend for the MySQL library management system."""

import json
import os
from pathlib import Path
from typing import Any

import mysql.connector
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from werkzeug.exceptions import BadRequest, UnsupportedMediaType

load_dotenv()

app = Flask(__name__)

# MySQL login details are read from .env so passwords never need to be in code.
MYSQL_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "localhost"),
    "port": int(os.getenv("MYSQL_PORT", "3306")),
    "user": os.getenv("MYSQL_USER", "root"),
    "password": os.getenv("MYSQL_PASSWORD", ""),
    "database": os.getenv("MYSQL_DATABASE", "library_management"),
}


def get_connection() -> mysql.connector.MySQLConnection:
    """Open one database connection for a request or setup operation."""
    # Pure-Python mode avoids native connector crashes on newer Python runtimes.
    return mysql.connector.connect(**MYSQL_CONFIG, use_pure=True)


def initialize_database() -> None:
    """Create the books table and import old JSON records into an empty table."""
    connection = get_connection()
    try:
        cursor = connection.cursor()
        # Ye table katalog, availability aur borrowing ki basic details rakhti hai.
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                author VARCHAR(255) NOT NULL,
                category VARCHAR(100) NOT NULL DEFAULT 'General',
                isbn VARCHAR(32) NULL,
                status ENUM('available', 'issued') NOT NULL DEFAULT 'available',
                borrower VARCHAR(255) NULL,
                issued_at DATETIME NULL,
                created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
            ) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci
            """
        )
        cursor.execute("SELECT COUNT(*) FROM books")
        book_count = cursor.fetchone()[0]
        legacy_file = Path(__file__).with_name("books.json")

        # Purani JSON file sirf khaali table me ek baar import hoti hai.
        if book_count == 0 and legacy_file.exists():
            with legacy_file.open("r", encoding="utf-8") as file:
                legacy_books = json.load(file)
            if not isinstance(legacy_books, list):
                raise ValueError("books.json must contain a list of books.")

            for book in legacy_books:
                if not isinstance(book, dict):
                    continue
                title = str(book.get("name", "")).strip()
                author = str(book.get("author", "")).strip()
                if not title or not author:
                    continue

                status = (
                    "issued"
                    if str(book.get("status", "")).lower() in {"issue", "issued"}
                    else "available"
                )
                issued_at = book.get("Issue_date") if status == "issued" else None
                book_id = book.get("id")
                if isinstance(book_id, int) and book_id > 0:
                    cursor.execute(
                        """
                        INSERT INTO books (id, title, author, status, borrower, issued_at)
                        VALUES (%s, %s, %s, %s, %s, %s)
                        """,
                        (
                            book_id,
                            title,
                            author,
                            status,
                            book.get("student_name") if status == "issued" else None,
                            issued_at,
                        ),
                    )
                else:
                    cursor.execute(
                        """
                        INSERT INTO books (title, author, status, borrower, issued_at)
                        VALUES (%s, %s, %s, %s, %s)
                        """,
                        (
                            title,
                            author,
                            status,
                            book.get("student_name") if status == "issued" else None,
                            issued_at,
                        ),
                    )
        connection.commit()
        cursor.close()
    finally:
        connection.close()


def get_book_payload() -> dict[str, str | None] | None:
    """Validate and normalize book fields sent by the browser."""
    data: Any = request.get_json()
    if not isinstance(data, dict):
        return None

    title = str(data.get("title", "")).strip()
    author = str(data.get("author", "")).strip()
    category = str(data.get("category", "General")).strip() or "General"
    isbn = str(data.get("isbn", "")).strip() or None

    if not title or not author:
        return None
    if len(title) > 255 or len(author) > 255 or len(category) > 100:
        return None
    if isbn is not None and len(isbn) > 32:
        return None

    return {"title": title, "author": author, "category": category, "isbn": isbn}


@app.get("/")
def home():
    """Serve the web frontend."""
    return render_template("index.html")


@app.get("/api/books")
def list_books():
    """Browser ke liye search results aur dashboard ke total ek saath bheje."""
    search = request.args.get("q", "").strip()
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        if search:
            pattern = f"%{search}%"
            cursor.execute(
                """
                SELECT id, title, author, category, isbn, status, borrower, issued_at
                FROM books
                WHERE title LIKE %s OR author LIKE %s OR category LIKE %s OR isbn LIKE %s
                ORDER BY title
                """,
                (pattern, pattern, pattern, pattern),
            )
        else:
            cursor.execute(
                """
                SELECT id, title, author, category, isbn, status, borrower, issued_at
                FROM books ORDER BY title
                """
            )
        books = cursor.fetchall()
        cursor.execute(
            """
            SELECT COUNT(*) AS total,
                   CAST(COALESCE(SUM(status = 'available'), 0) AS UNSIGNED) AS available,
                   CAST(COALESCE(SUM(status = 'issued'), 0) AS UNSIGNED) AS issued
            FROM books
            """
        )
        stats = cursor.fetchone()
        cursor.close()
        return jsonify({"books": books, "stats": stats})
    finally:
        connection.close()


@app.post("/api/books")
def add_book():
    """Form se aayi kitab ko MySQL me save kare."""
    book = get_book_payload()
    if book is None:
        return jsonify({"error": "Title and author are required; check field lengths."}), 400

    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO books (title, author, category, isbn) VALUES (%s, %s, %s, %s)",
            (book["title"], book["author"], book["category"], book["isbn"]),
        )
        connection.commit()
        new_id = cursor.lastrowid
        cursor.close()
        return jsonify({"message": "Book added.", "id": new_id}), 201
    finally:
        connection.close()


@app.put("/api/books/<int:book_id>")
def update_book(book_id: int):
    """Maujooda kitab ki katalog details badle."""
    book = get_book_payload()
    if book is None:
        return jsonify({"error": "Title and author are required; check field lengths."}), 400

    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE books SET title = %s, author = %s, category = %s, isbn = %s
            WHERE id = %s
            """,
            (book["title"], book["author"], book["category"], book["isbn"], book_id),
        )
        if cursor.rowcount == 0:
            cursor.execute("SELECT id FROM books WHERE id = %s", (book_id,))
            if cursor.fetchone() is None:
                cursor.close()
                return jsonify({"error": "Book not found."}), 404
        connection.commit()
        cursor.close()
        return jsonify({"message": "Book updated."})
    finally:
        connection.close()


@app.delete("/api/books/<int:book_id>")
def delete_book(book_id: int):
    """Sirf available kitab delete ho; issued kitab pehle return karni hogi."""
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM books WHERE id = %s AND status = 'available'",
            (book_id,),
        )
        deleted = cursor.rowcount
        connection.commit()
        if not deleted:
            cursor.execute("SELECT status FROM books WHERE id = %s", (book_id,))
            book = cursor.fetchone()
            cursor.close()
            if book is None:
                return jsonify({"error": "Book not found."}), 404
            return jsonify({"error": "Return this book before deleting it."}), 409
        cursor.close()
        return jsonify({"message": "Book deleted."})
    finally:
        connection.close()


@app.post("/api/books/<int:book_id>/issue")
def issue_book(book_id: int):
    """Available kitab borrower ko issue kare aur tareekh record kare."""
    data: Any = request.get_json()
    borrower = str(data.get("borrower", "")).strip() if isinstance(data, dict) else ""
    if not borrower or len(borrower) > 255:
        return jsonify({"error": "Enter a borrower name (up to 255 characters)."}), 400

    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE books
            SET status = 'issued', borrower = %s, issued_at = NOW()
            WHERE id = %s AND status = 'available'
            """,
            (borrower, book_id),
        )
        if cursor.rowcount == 0:
            cursor.execute("SELECT status FROM books WHERE id = %s", (book_id,))
            book = cursor.fetchone()
            cursor.close()
            if book is None:
                return jsonify({"error": "Book not found."}), 404
            return jsonify({"error": "This book is already issued."}), 409
        connection.commit()
        cursor.close()
        return jsonify({"message": "Book issued."})
    finally:
        connection.close()


@app.post("/api/books/<int:book_id>/return")
def return_book(book_id: int):
    """Return ke baad kitab ko dobara available mark kare."""
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE books
            SET status = 'available', borrower = NULL, issued_at = NULL
            WHERE id = %s AND status = 'issued'
            """,
            (book_id,),
        )
        if cursor.rowcount == 0:
            cursor.execute("SELECT id FROM books WHERE id = %s", (book_id,))
            exists = cursor.fetchone()
            cursor.close()
            if exists is None:
                return jsonify({"error": "Book not found."}), 404
            return jsonify({"error": "This book is already available."}), 409
        connection.commit()
        cursor.close()
        return jsonify({"message": "Book returned."})
    finally:
        connection.close()


@app.errorhandler(BadRequest)
def handle_bad_request(error: BadRequest):
    """Keep invalid JSON/API input errors readable in the browser."""
    if request.path.startswith("/api/"):
        return jsonify({"error": "Invalid request data."}), 400
    return error


@app.errorhandler(UnsupportedMediaType)
def handle_unsupported_media_type(error: UnsupportedMediaType):
    """Tell API callers when a JSON request is missing its content type."""
    if request.path.startswith("/api/"):
        return jsonify({"error": "Send API request data as JSON."}), 415
    return error


@app.errorhandler(404)
def handle_not_found(error):
    """Return API errors as JSON instead of an HTML error page."""
    if request.path.startswith("/api/"):
        return jsonify({"error": "Endpoint not found."}), 404
    return error


@app.errorhandler(mysql.connector.Error)
def handle_database_error(error: mysql.connector.Error):
    """Show a useful API message and keep the full database error in the terminal."""
    app.logger.exception("MySQL request failed: %s", error)
    if request.path.startswith("/api/"):
        return jsonify({"error": "Database error. Check the MySQL service and .env settings."}), 503
    return "Database error. Check the MySQL service and .env settings.", 503


if __name__ == "__main__":
    # Server start se pehle table banti hai; setup failure terminal me clearly dikhega.
    initialize_database()
    app.run(debug=os.getenv("FLASK_DEBUG", "false").lower() == "true")
