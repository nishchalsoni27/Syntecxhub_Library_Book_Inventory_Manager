# ============================================================
#   Project - 2 : Library Book Inventory Manager
#   Author     : Nishchal Soni
#   Institute  : SyntecxHub
# ============================================================

import json
import os
from datetime import date

DATA_FILE = "library_data.json"


# ── Book Class ───────────────────────────────────────────────

class Book:
    def __init__(self, book_id, title, author, genre, year, copies=1):
        self.book_id  = book_id
        self.title    = title
        self.author   = author
        self.genre    = genre
        self.year     = int(year)
        self.copies   = int(copies)          # total copies
        self.issued   = 0                    # currently issued out

    # ── serialisation ──────────────────────────────────────
    def to_dict(self):
        return {
            "book_id" : self.book_id,
            "title"   : self.title,
            "author"  : self.author,
            "genre"   : self.genre,
            "year"    : self.year,
            "copies"  : self.copies,
            "issued"  : self.issued,
        }

    @classmethod
    def from_dict(cls, d):
        b = cls(d["book_id"], d["title"], d["author"],
                d["genre"], d["year"], d["copies"])
        b.issued = d.get("issued", 0)
        return b

    # ── helpers ────────────────────────────────────────────
    @property
    def available(self):
        return self.copies - self.issued

    def __str__(self):
        status = f"Available: {self.available}/{self.copies}"
        return (f"[{self.book_id}] '{self.title}' by {self.author} "
                f"({self.year}) | Genre: {self.genre} | {status}")


# ── Library Class ────────────────────────────────────────────

class Library:
    def __init__(self):
        # HashMap-like dict for O(1) lookup by book_id
        self._books: dict[str, Book] = {}
        self._load()

    # ── persistence ────────────────────────────────────────

    def _load(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r") as f:
                    data = json.load(f)
                for d in data:
                    b = Book.from_dict(d)
                    self._books[b.book_id] = b
                print(f"  ✔  Loaded {len(self._books)} book(s) from '{DATA_FILE}'.")
            except (json.JSONDecodeError, KeyError):
                print("  ⚠  Data file is corrupted. Starting with empty inventory.")
        else:
            print("  ℹ  No existing data found. Starting fresh.")

    def _save(self):
        with open(DATA_FILE, "w") as f:
            json.dump([b.to_dict() for b in self._books.values()], f, indent=2)

    # ── CRUD operations ────────────────────────────────────

    def add_book(self, book_id, title, author, genre, year, copies=1):
        bid = book_id.upper()
        if bid in self._books:
            # If same book already exists, increase copies
            self._books[bid].copies += int(copies)
            print(f"  ✔  Book ID '{bid}' already exists. "
                  f"Copies updated to {self._books[bid].copies}.")
        else:
            self._books[bid] = Book(bid, title, author, genre, year, copies)
            print(f"  ✔  Book '{title}' added successfully.")
        self._save()

    def remove_book(self, book_id):
        bid = book_id.upper()
        if bid not in self._books:
            print(f"  ✘  Book ID '{bid}' not found.")
            return
        title = self._books[bid].title
        del self._books[bid]
        self._save()
        print(f"  ✔  Book '{title}' removed from inventory.")

    # ── Issue / Return ──────────────────────────────────────

    def issue_book(self, book_id):
        bid = book_id.upper()
        if bid not in self._books:
            print(f"  ✘  Book ID '{bid}' not found.")
            return
        book = self._books[bid]
        if book.available <= 0:
            print(f"  ✘  No available copies of '{book.title}' to issue.")
            return
        book.issued += 1
        self._save()
        print(f"  ✔  '{book.title}' issued. "
              f"Remaining copies: {book.available}/{book.copies}")

    def return_book(self, book_id):
        bid = book_id.upper()
        if bid not in self._books:
            print(f"  ✘  Book ID '{bid}' not found.")
            return
        book = self._books[bid]
        if book.issued <= 0:
            print(f"  ✘  No issued copies to return for '{book.title}'.")
            return
        book.issued -= 1
        self._save()
        print(f"  ✔  '{book.title}' returned. "
              f"Available copies: {book.available}/{book.copies}")

    # ── Search ─────────────────────────────────────────────

    def search(self, keyword, field="both"):
        """
        Search by title, author, or both.
        field: 'title' | 'author' | 'both'
        """
        kw = keyword.lower()
        results = []
        for book in self._books.values():
            match_title  = kw in book.title.lower()
            match_author = kw in book.author.lower()
            if field == "title"  and match_title:  results.append(book)
            elif field == "author" and match_author: results.append(book)
            elif field == "both" and (match_title or match_author): results.append(book)
        return results

    # ── Reports ────────────────────────────────────────────

    def report(self):
        total_titles  = len(self._books)
        total_copies  = sum(b.copies  for b in self._books.values())
        total_issued  = sum(b.issued  for b in self._books.values())
        total_avail   = total_copies - total_issued

        print("\n" + "=" * 45)
        print("         📊  Library Report")
        print("=" * 45)
        print(f"  Total unique titles : {total_titles}")
        print(f"  Total copies        : {total_copies}")
        print(f"  Currently issued    : {total_issued}")
        print(f"  Available           : {total_avail}")
        print(f"  Report generated    : {date.today()}")
        print("=" * 45)

    def list_all(self):
        if not self._books:
            print("  ℹ  Inventory is empty.")
            return
        print("\n" + "-" * 60)
        for book in self._books.values():
            print(" ", book)
        print("-" * 60)


# ── Input helpers ────────────────────────────────────────────

def input_strip(prompt):
    return input(prompt).strip()


def get_nonempty(prompt):
    while True:
        val = input_strip(prompt)
        if val:
            return val
        print("  ⚠  This field cannot be empty.")


def get_int(prompt):
    while True:
        try:
            val = int(input_strip(prompt))
            if val > 0:
                return val
            print("  ⚠  Please enter a positive integer.")
        except ValueError:
            print("  ⚠  Invalid number.")


# ── Menu ─────────────────────────────────────────────────────

def print_banner():
    print("\n" + "=" * 55)
    print("    📚  Library Book Inventory Manager")
    print("        Author : Nishchal Soni  |  SyntecxHub")
    print("=" * 55)


def print_menu():
    print("""
  ┌─────────────────────────────────────┐
  │  1. Add Book                        │
  │  2. Remove Book                     │
  │  3. Issue Book                      │
  │  4. Return Book                     │
  │  5. Search Books                    │
  │  6. List All Books                  │
  │  7. View Report                     │
  │  8. Exit                            │
  └─────────────────────────────────────┘""")


# ── Main ─────────────────────────────────────────────────────

def main():
    print_banner()
    lib = Library()

    while True:
        print_menu()
        choice = input_strip("  Your choice: ")

        if choice == '1':
            print("\n  ── Add Book ──")
            bid    = get_nonempty("  Book ID     : ")
            title  = get_nonempty("  Title       : ")
            author = get_nonempty("  Author      : ")
            genre  = get_nonempty("  Genre       : ")
            year   = get_int("  Year        : ")
            copies = get_int("  # of Copies : ")
            lib.add_book(bid, title, author, genre, year, copies)

        elif choice == '2':
            print("\n  ── Remove Book ──")
            bid = get_nonempty("  Book ID to remove: ")
            lib.remove_book(bid)

        elif choice == '3':
            print("\n  ── Issue Book ──")
            bid = get_nonempty("  Book ID to issue: ")
            lib.issue_book(bid)

        elif choice == '4':
            print("\n  ── Return Book ──")
            bid = get_nonempty("  Book ID to return: ")
            lib.return_book(bid)

        elif choice == '5':
            print("\n  ── Search Books ──")
            print("  Search by: [1] Title  [2] Author  [3] Both")
            opt = input_strip("  Choice: ")
            field_map = {'1': 'title', '2': 'author', '3': 'both'}
            field = field_map.get(opt, 'both')
            kw = get_nonempty("  Keyword: ")
            results = lib.search(kw, field)
            if results:
                print(f"\n  Found {len(results)} result(s):")
                print("-" * 60)
                for b in results:
                    print(" ", b)
                print("-" * 60)
            else:
                print(f"  ✘  No books found matching '{kw}'.")

        elif choice == '6':
            print("\n  ── All Books ──")
            lib.list_all()

        elif choice == '7':
            lib.report()

        elif choice == '8':
            print("\n  Goodbye! — Nishchal Soni\n")
            break

        else:
            print("\n  ⚠  Invalid choice. Please enter 1–8.")


if __name__ == "__main__":
    main()
