from typing import List, Dict, Optional
from datetime import date, timedelta
from models.book import Book
from models.member import Member
from exceptions.library_exceptions import (
    BookNotFoundException,
    MemberNotFoundException,
    BookNotAvailableException,
    CheckoutLimitExceededException,
    FineLimitExceededException
)

class Library:
    """
    Manages books and members in the library system.
    """
    def __init__(self):
        self.books: Dict[str, Book] = {}
        self.members: Dict[str, Member] = {}
        self._daily_fine_rate = 0.50
        self._max_fines_limit = 10.00
        self._max_books_per_member = 3
        self._loan_period_days = 14

    # 1. Add Book
    def add_book(self, isbn: str, title: str, author: str) -> None:
        new_book = Book(isbn, title, author)
        self.books[isbn] = new_book

    # 2. Register Member
    def register_member(self, member_id: str, name: str) -> None:
        new_member = Member(member_id, name)
        self.members[member_id] = new_member

    # 3. Checkout Book
    def checkout_book(self, member_id: str, isbn: str) -> None:
        if member_id not in self.members:
            raise MemberNotFoundException(f"Member with ID {member_id} not found.")
        if isbn not in self.books:
            raise BookNotFoundException(f"Book with ISBN {isbn} not found.")

        member = self.members[member_id]
        book = self.books[isbn]

        if len(member.borrowed_books) >= self._max_books_per_member:
            raise CheckoutLimitExceededException(f"Member has reached the limit of {self._max_books_per_member} borrowed books.")

        total_fines = self.calculate_fine(member_id)
        if total_fines > self._max_fines_limit:
            raise FineLimitExceededException(f"Member has outstanding fines of ${total_fines:.2f}, which exceeds the limit of ${self._max_fines_limit}.")

        if not book.is_available:
            raise BookNotAvailableException(f"Book '{book.title}' is currently checked out.")

        checkout_date = date.today()
        due_date = checkout_date + timedelta(days=self._loan_period_days)
        
        member.borrowed_books[isbn] = {
            'book': book,
            'checkout_date': checkout_date,
            'due_date': due_date
        }
        book.is_available = False

    # 4. Return Book
    def return_book(self, member_id: str, isbn: str, return_date: date = None) -> None:
        if member_id not in self.members:
            raise MemberNotFoundException(f"Member with ID {member_id} not found.")
        
        member = self.members[member_id]
        
        if isbn not in member.borrowed_books:
            if isbn not in self.books:
                 raise BookNotFoundException(f"Book with ISBN {isbn} not found.")
            else:
                 raise Exception(f"Member {member.name} does not have book {isbn} checked out.")

        loan_info = member.borrowed_books.pop(isbn)
        book = loan_info['book']
        due_date = loan_info['due_date']
        if return_date is None:
            return_date = date.today()

        overdue_days = (return_date - due_date).days
        fine = 0.0
        if overdue_days > 0:
            fine = overdue_days * self._daily_fine_rate
            member.fine_balance += fine

        book.is_available = True
        
        member.borrowing_history.append({
            'isbn': isbn,
            'title': book.title,
            'checkout_date': loan_info['checkout_date'],
            'due_date': due_date,
            'return_date': return_date,
            'fine': fine
        })

    # 5. Calculate Fine
    def calculate_fine(self, member_id: str) -> float:
        if member_id not in self.members:
            raise MemberNotFoundException(f"Member with ID {member_id} not found.")
        
        member = self.members[member_id]
        current_balance = member.fine_balance
        
        accrued_fines = 0.0
        today = date.today()
        for loan in member.borrowed_books.values():
            due_date = loan['due_date']
            if today > due_date:
                overdue_days = (today - due_date).days
                accrued_fines += overdue_days * self._daily_fine_rate
        
        return current_balance + accrued_fines

    # 6. Get Available Books
    def get_available_books(self) -> List[Book]:
        return [book for book in self.books.values() if book.is_available]

    # 7. Get Member Borrowing History
    def get_member_borrowing_history(self, member_id: str) -> List[Dict]:
        if member_id not in self.members:
            raise MemberNotFoundException(f"Member with ID {member_id} not found.")
        return self.members[member_id].borrowing_history
