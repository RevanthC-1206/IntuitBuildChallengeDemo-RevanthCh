class LibraryException(Exception):
    """Base exception for library system."""
    pass

class BookNotFoundException(LibraryException):
    """Raised when a book is not found."""
    pass

class BookNotAvailableException(LibraryException):
    """Raised when a book is already checked out."""
    pass

class MemberNotFoundException(LibraryException):
    """Raised when a member is not registered."""
    pass

class CheckoutLimitExceededException(LibraryException):
    """Raised when a member tries to borrow more than the allowed limit."""
    pass

class FineLimitExceededException(LibraryException):
    """Raised when a member has too many unpaid fines."""
    pass
