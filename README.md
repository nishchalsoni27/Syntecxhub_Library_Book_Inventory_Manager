# 📚 Library Book Inventory Manager
### Project - 2 | SyntecxHub
**Author:** Nishchal Soni

---

## 📌 Overview

A command-line **Library Book Inventory Manager** built in Python that lets you add, search, issue, and return books — with all data persisted to a local JSON file so nothing is lost between sessions.

---

## 🚀 Features

| Feature | Description |
|---|---|
| ➕ Add Book | Add new books with ID, title, author, genre, year, and copies |
| ❌ Remove Book | Delete a book from the inventory by its ID |
| 📤 Issue Book | Issue a copy of a book to a user (tracks count) |
| 📥 Return Book | Return an issued book and update availability |
| 🔍 Search | Search books by title, author, or both |
| 📋 List All | Display the complete inventory |
| 📊 Report | View total titles, copies, issued count, and available count |
| 💾 Persistence | All data saved automatically to `library_data.json` |

---

## 🛠️ Tech Concepts Used

- **OOP** — `Book` class and `Library` class with encapsulation
- **HashMap-like dicts** — Python `dict` for O(1) book lookup by ID
- **JSON persistence** — Data saved/loaded from `library_data.json`
- **Collections & Iteration** — Lists and dicts for search and reports
- **Input validation** — Loops until valid input is provided

---

## 📂 Project Structure

```
project-2/
│
├── library_manager.py     # Main application
├── library_data.json      # Auto-generated data file (created on first run)
└── README.md              # This file
```

---

## ▶️ How to Run

Make sure you have **Python 3.7+** installed.

```bash
python library_manager.py
```

No external libraries needed — only the Python standard library.

---

## 🖥️ Menu Options

```
┌─────────────────────────────────────┐
│  1. Add Book                        │
│  2. Remove Book                     │
│  3. Issue Book                      │
│  4. Return Book                     │
│  5. Search Books                    │
│  6. List All Books                  │
│  7. View Report                     │
│  8. Exit                            │
└─────────────────────────────────────┘
```

---

## 💡 Sample Usage

### Adding a book
```
  Book ID     : B001
  Title       : The Alchemist
  Author      : Paulo Coelho
  Genre       : Fiction
  Year        : 1988
  # of Copies : 3
  ✔  Book 'The Alchemist' added successfully.
```

### Issuing a book
```
  Book ID to issue: B001
  ✔  'The Alchemist' issued. Remaining copies: 2/3
```

### Searching
```
  Keyword: Paulo
  Found 1 result(s):
  [B001] 'The Alchemist' by Paulo Coelho (1988) | Genre: Fiction | Available: 2/3
```

### Report
```
  Total unique titles : 5
  Total copies        : 12
  Currently issued    : 3
  Available           : 9
  Report generated    : 2026-05-24
```

---

## 📝 Data File (library_data.json)

All books are auto-saved to `library_data.json` in the same directory. On next startup, the data is reloaded automatically. Example:

```json
[
  {
    "book_id": "B001",
    "title": "The Alchemist",
    "author": "Paulo Coelho",
    "genre": "Fiction",
    "year": 1988,
    "copies": 3,
    "issued": 1
  }
]
```

---

## 🎓 Learning Outcomes

- Building classes and using OOP in Python
- Using dictionaries as hash maps for fast lookup
- File I/O with JSON for data persistence
- Search and filter operations using iteration
- Input validation and error handling

---

*Built with ❤️ by **Nishchal Soni** | SyntecxHub — CREATE | THINK | SOLVE*
