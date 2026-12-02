# Library Desk — Library Management System

Ye browser par chalne wala library system Python, Flask, MySQL, HTML, CSS aur JavaScript me bana hai. Browser Flask API se baat karta hai; Flask kitab aur issue/return ka data MySQL me save karta hai.

## Kya kar sakta hai?

- Kitab add, search, edit aur delete karein.
- Kitab kisi borrower ko issue karein aur issue date dekhein.
- Kitab return karke availability update karein.
- Total, available aur issued kitabon ke dashboard counts dekhein.
- Purani root-level `books.json` file ko MySQL table khaali hone par pehli baar import karein.

## 1. Python aur packages install karein

Python 3.10 ya usse naya version chahiye. PowerShell me check karein:

```powershell
py --version
```

Project folder me virtual environment banayein aur dependencies install karein:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 2. MySQL taiyar karein

MySQL Server service chalu karein. MySQL Workbench ya MySQL command line me database banayein:

```sql
CREATE DATABASE library_management
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;
```

App ke liye alag MySQL user banane ka example (password ko apne strong password se badlein):

```sql
CREATE USER 'library_app'@'localhost' IDENTIFIED BY 'replace_this_with_a_password';
GRANT ALL PRIVILEGES ON library_management.* TO 'library_app'@'localhost';
```

App pehli baar chalne par `books` table khud banayega. Local MySQL settings ke liye `.env` file banayein:

```powershell
Copy-Item .env.example .env
notepad .env
```

`.env` me isi MySQL user/password ya kisi aur database account ko set karein jise `library_management` me table banane aur data padhne/likhne ki permission ho. Apni `.env` file kisi ke saath share ya commit na karein.

## 3. Website chalu karein

```powershell
.\.venv\Scripts\python.exe LIBRARY_MANAGEMENT_SYSTEM.py
```

Browser me <http://127.0.0.1:5000> kholein. Website chalte waqt terminal khula rakhein; band karne ke liye `Ctrl+C` dabayein.

Purani `books.json` file tabhi import hoti hai jab database ka `books` table khaali ho. Pehle import ke baad MySQL hi data ka source hai; website JSON file ko badalti nahi hai.

## Project me kya kahan hai?

- `LIBRARY_MANAGEMENT_SYSTEM.py` — Flask routes, input validation, MySQL queries aur pehli baar purana data import karna.
- `templates/index.html` — browser page aur kitab ke forms.
- `static/style.css` — phone/desktop ke liye page styling.
- `static/app.js` — browser ke buttons/search aur Flask API requests.
- `.env.example` — local MySQL settings ka sample; ise `.env` me copy karein.
- `books.json` — pehli import ke liye purana sample data.

Backend API ke raste:

| Method | URL | Purpose |
| --- | --- | --- |
| `GET` | `/api/books?q=...` | Search books and get dashboard counts |
| `POST` | `/api/books` | Add a book |
| `PUT` | `/api/books/<id>` | Edit a book |
| `DELETE` | `/api/books/<id>` | Delete an available book |
| `POST` | `/api/books/<id>/issue` | Issue an available book |
| `POST` | `/api/books/<id>/return` | Return an issued book |

Ye project local library ke liye hai. Isme user accounts/login nahi hain; Flask development server ko seedha public internet par expose na karein.
