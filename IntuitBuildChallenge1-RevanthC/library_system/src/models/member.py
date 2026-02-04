from typing import List, Dict, Any
from datetime import date

class Member:
    """
    Represents a library member.
    """
    def __init__(self, member_id: str, name: str):
        self.member_id = member_id
        self.name = name
        # Stores active loans. Key: ISBN, Value: Dict with 'book', 'checkout_date', 'due_date'
        self.borrowed_books: Dict[str, Dict[str, Any]] = {} 
        self.fine_balance = 0.0
        # Stores history of returned books. List of dicts.
        self.borrowing_history: List[Dict[str, Any]] = []

    def __str__(self):
        return f"Member(ID: {self.member_id}, Name: {self.name}, Fines: ${self.fine_balance:.2f})"
