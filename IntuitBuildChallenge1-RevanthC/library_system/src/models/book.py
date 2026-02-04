class Book:
    """
    Represents a book in the library.
    """
    def __init__(self, isbn: str, title: str, author: str):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.is_available = True

    def __str__(self):
        return f"Book(ISBN: {self.isbn}, Title: '{self.title}', Author: {self.author}, Available: {self.is_available})"
