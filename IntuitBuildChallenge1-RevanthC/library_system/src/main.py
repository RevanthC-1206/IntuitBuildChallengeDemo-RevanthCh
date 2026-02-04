from datetime import date, timedelta
from services.library_service import Library
from exceptions.library_exceptions import LibraryException

def main():
    print("=== Library Book Checkout System Demo ===")
    
    # Initialize Library
    lib = Library()

    # 1. Add Books
    print("\n--- Adding Books ---")
    books = [
        ("ISBN001", "The Great Gatsby", "F. Scott Fitzgerald"),
        ("ISBN002", "1984", "George Orwell"),
        ("ISBN003", "Python Crash Course", "Eric Matthes"),
        ("ISBN004", "Clean Code", "Robert C. Martin")
    ]
    for isbn, title, author in books:
        lib.add_book(isbn, title, author)
        print(f"Book added: {title} (ISBN: {isbn})")

    # 2. Register Members
    print("\n--- Registering Members ---")
    members = [("MEM001", "Alice Smith"), ("MEM002", "Bob Jones")]
    for mid, name in members:
        lib.register_member(mid, name)
        print(f"Member registered: {name} (ID: {mid})")

    # 3. Checkout Books
    print("\n--- Checking out Books ---")
    try:
        
        print(">> Alice (MEM001) attempting to checkout 'The Great Gatsby'...")
        lib.checkout_book("MEM001", "ISBN001")
        print("   Success: Borrowed 'The Great Gatsby'.")

        print(">> Alice (MEM001) attempting to checkout '1984'...")
        lib.checkout_book("MEM001", "ISBN002")
        print("   Success: Borrowed '1984'.")

        print(">> Alice (MEM001) attempting to checkout 'Python Crash Course'...")
        lib.checkout_book("MEM001", "ISBN003")
        print("   Success: Borrowed 'Python Crash Course'.")
        
  
        print(f"\nAvailable books: {[b.title for b in lib.get_available_books()]}")

        # Try to borrow a 4th book (Should perform Exception)
        print("\n>> Alice (MEM001) attempting to checkout 4th book 'Clean Code':")
        lib.checkout_book("MEM001", "ISBN004")
    except LibraryException as e:
        print(f"Error: {e}")

    # 4. Return Book
    print("\n--- Returning Books ---")
    try:
        print(">> Alice returning '1984'...")
        lib.return_book("MEM001", "ISBN002")
        print("   Success: '1984' returned.")
        
        print("\nAvailable books after return:")
        print([b.title for b in lib.get_available_books()])
    except LibraryException as e:
        print(f"Error: {e}")

    print("\n--- Simulating Overdue Return ---")
    # If checked out today (Jan 24), due date is +14 days (Feb 07).
    # We simulate returning it on Feb 10 (3 days late).
    
    simulated_return_date = date.today() + timedelta(days=17) # 14 days loan + 3 days overdue
    print(f"Simulating returning 'The Great Gatsby' on {simulated_return_date} (3 days late).")

    try:
        lib.return_book("MEM001", "ISBN001", return_date=simulated_return_date)
        print(f"   Success: 'The Great Gatsby' returned on {simulated_return_date}.")
    except LibraryException as e:
        print(f"Error: {e}")

    print(f"Alice's Final Fine Balance: ${lib.members['MEM001'].fine_balance:.2f}")

    # 6. Borrowing History
    print("\n--- Borrowing History for Alice ---")
    history = lib.get_member_borrowing_history("MEM001")
    for record in history:
        print(record)

if __name__ == "__main__":
    main()