// Browser ke button/search Flask API ko call karte hain; data MySQL se aata hai.
const tableBody = document.querySelector("#books-table");
const messageBox = document.querySelector("#message");
const searchInput = document.querySelector("#search-input");
const bookDialog = document.querySelector("#book-dialog");
const issueDialog = document.querySelector("#issue-dialog");
const bookForm = document.querySelector("#book-form");
const issueForm = document.querySelector("#issue-form");
let searchTimer;

async function api(url, options = {}) {
    const response = await fetch(url, {
        ...options,
        headers: {
            ...(options.body ? { "Content-Type": "application/json" } : {}),
            ...options.headers,
        },
    });
    const responseText = await response.text();
    let result;
    try {
        result = JSON.parse(responseText);
    } catch {
        throw new Error(`Server returned an unexpected response (${response.status}). Check the terminal.`);
    }
    if (!response.ok) {
        throw new Error(result.error || "The request could not be completed.");
    }
    return result;
}

function showMessage(text, success = false) {
    messageBox.textContent = text;
    messageBox.classList.toggle("success", success);
    messageBox.hidden = false;
}

function clearMessage() {
    messageBox.hidden = true;
    messageBox.textContent = "";
    messageBox.classList.remove("success");
}

function escapeHtml(value) {
    return String(value ?? "").replace(/[&<>"']/g, (character) => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;",
    })[character]);
}

function formatDate(value) {
    if (!value) return "";
    const date = new Date(value);
    return Number.isNaN(date.getTime()) ? "" : date.toLocaleDateString();
}

function renderBooks(books) {
    if (!books.length) {
        tableBody.innerHTML = '<tr><td class="table-state" colspan="5">No books found. Add your first book to get started.</td></tr>';
        return;
    }

    tableBody.innerHTML = books.map((book) => {
        const issued = book.status === "issued";
        const status = issued
            ? `<span class="status-badge issued">● Issued</span><span class="borrower-note">${escapeHtml(book.borrower || "Borrower not recorded")}${book.issued_at ? ` · ${escapeHtml(formatDate(book.issued_at))}` : ""}</span>`
            : '<span class="status-badge available">● Available</span>';
        const circulationAction = issued
            ? `<button class="action-button" data-action="return" data-id="${book.id}">Return</button>`
            : `<button class="action-button" data-action="issue" data-id="${book.id}" data-title="${escapeHtml(book.title)}">Issue</button>`;

        return `<tr>
            <td><div class="book-title">${escapeHtml(book.title)}</div><div class="book-author">${escapeHtml(book.author)}</div></td>
            <td>${escapeHtml(book.category || "General")}</td>
            <td>${escapeHtml(book.isbn || "—")}</td>
            <td>${status}</td>
            <td><div class="action-group">
                ${circulationAction}
                <button class="action-button" data-action="edit" data-id="${book.id}">Edit</button>
                <button class="action-button danger" data-action="delete" data-id="${book.id}">Delete</button>
            </div></td>
        </tr>`;
    }).join("");
}

async function loadBooks() {
    tableBody.innerHTML = '<tr><td class="table-state" colspan="5">Loading your books…</td></tr>';
    try {
        const query = new URLSearchParams({ q: searchInput.value.trim() });
        const result = await api(`/api/books?${query}`);
        renderBooks(result.books);
        document.querySelector("#total-count").textContent = result.stats.total;
        document.querySelector("#available-count").textContent = result.stats.available;
        document.querySelector("#issued-count").textContent = result.stats.issued;
        document.querySelector("#result-count").textContent =
            `${result.books.length} ${result.books.length === 1 ? "book" : "books"} shown`;
    } catch (error) {
        tableBody.innerHTML = '<tr><td class="table-state" colspan="5">Could not load the library.</td></tr>';
        showMessage(error.message);
    }
}

function openBookDialog(book = null) {
    bookForm.reset();
    bookForm.dataset.bookId = book ? String(book.id) : "";
    document.querySelector("#book-dialog-title").textContent = book ? "Edit book" : "Add a book";
    bookForm.elements.title.value = book?.title || "";
    bookForm.elements.author.value = book?.author || "";
    bookForm.elements.category.value = book?.category || "";
    bookForm.elements.isbn.value = book?.isbn || "";
    bookDialog.showModal();
}

document.querySelector("#add-book-button").addEventListener("click", () => openBookDialog());

bookForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const bookId = bookForm.dataset.bookId;
    const book = Object.fromEntries(new FormData(bookForm).entries());
    const url = bookId ? `/api/books/${bookId}` : "/api/books";
    const method = bookId ? "PUT" : "POST";
    try {
        const result = await api(url, { method, body: JSON.stringify(book) });
        bookDialog.close();
        showMessage(result.message, true);
        await loadBooks();
    } catch (error) {
        showMessage(error.message);
    }
});

issueForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const bookId = issueForm.dataset.bookId;
    const borrower = issueForm.elements.borrower.value.trim();
    try {
        const result = await api(`/api/books/${bookId}/issue`, {
            method: "POST",
            body: JSON.stringify({ borrower }),
        });
        issueDialog.close();
        issueForm.reset();
        showMessage(result.message, true);
        await loadBooks();
    } catch (error) {
        showMessage(error.message);
    }
});

tableBody.addEventListener("click", async (event) => {
    const button = event.target.closest("button[data-action]");
    if (!button) return;

    const bookId = button.dataset.id;
    const action = button.dataset.action;
    clearMessage();

    if (action === "issue") {
        issueForm.dataset.bookId = bookId;
        document.querySelector("#issue-book-title").textContent = button.dataset.title;
        issueForm.reset();
        issueDialog.showModal();
        return;
    }

    try {
        if (action === "edit") {
            const result = await api("/api/books");
            const book = result.books.find((item) => String(item.id) === bookId);
            if (!book) throw new Error("Book not found. Refresh the page and try again.");
            openBookDialog(book);
            return;
        }

        if (action === "delete") {
            if (!window.confirm("Delete this book from the library?")) return;
            const result = await api(`/api/books/${bookId}`, { method: "DELETE" });
            showMessage(result.message, true);
        } else if (action === "return") {
            const result = await api(`/api/books/${bookId}/return`, { method: "POST" });
            showMessage(result.message, true);
        }
        await loadBooks();
    } catch (error) {
        showMessage(error.message);
    }
});

document.querySelectorAll("[data-close]").forEach((button) => {
    button.addEventListener("click", () => document.getElementById(button.dataset.close).close());
});

searchInput.addEventListener("input", () => {
    window.clearTimeout(searchTimer);
    searchTimer = window.setTimeout(loadBooks, 250);
});

document.addEventListener("keydown", (event) => {
    if (event.key === "/" && !["INPUT", "TEXTAREA"].includes(document.activeElement.tagName)) {
        event.preventDefault();
        searchInput.focus();
    }
});

loadBooks();
