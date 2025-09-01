"""
Library Management System

Task:
- Create functions to manage a library using dictionaries and lists.
- Each book is stored in a dictionary with fields: { "id": int, "title": str, "author": str, "available": bool }
- Users can borrow and return books.
- Support *args for searching books by multiple fields (title, author).
- Support **kwargs for adding optional book details like "year", "genre".


// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Books as a Book class.
- Library as a Library class with borrow() and return() methods.
"""

library = []

def add_book(book_id, title, author, **kwargs):
    """Add a new book into the library with flexible details."""
    
    for book in library:
        if book["id"] == book_id:
            return f"Book ID {book_id} already exists!"
    
    book = {
        "id": book_id,
        "title": title,
        "author": author,
        "available": True
    }
    
    book.update(kwargs)
    library.append(book)
    return f"Book '{title}' added successfully!"

def search_books(*args):
    """Search for books by multiple keywords (title, author)."""
    results = []
    for book in library:
        for keyword in args:
            if (keyword.lower() in book["title"].lower() or
                keyword.lower() in book["author"].lower()):
                results.append(book)
                break  # avoid duplicates if multiple keywords match
    return results if results else "No books found."

def borrow_book(book_id):
    """Borrow a book if available."""
    for book in library:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                return f"You borrowed '{book['title']}'."
            else:
                return f"Book '{book['title']}' not available."
    return f"Book with ID {book_id} not found."

def return_book(book_id):
    """Return a borrowed book."""
    for book in library:
        if book["id"] == book_id:
            if not book["available"]:
                book["available"] = True
                return f"You returned '{book['title']}'."
            else:
                return f"Book '{book['title']}' was not borrowed."
    return f"Book with ID {book_id} not found."


# ---------------- Example Usage ----------------
print(add_book(1, "1984", "George Orwell", year=1949, genre="Dystopian"))
print(add_book(2, "To Kill a Mockingbird", "Harper Lee", year=1960))
print(add_book(3, "Python Programming", "John Doe", genre="Education"))

print(search_books("python", "Orwell"))

print(borrow_book(1))
print(borrow_book(1)) 
print(return_book(1))
print(return_book(1))
