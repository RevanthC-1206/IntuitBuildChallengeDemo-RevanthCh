import unittest
from datetime import date, timedelta
import sys
import os

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from services.library_service import Library
from exceptions.library_exceptions import (
    BookNotFoundException,
    MemberNotFoundException,
    BookNotAvailableException,
    CheckoutLimitExceededException,
    FineLimitExceededException
)

class TestLibrarySystem(unittest.TestCase):
    def setUp(self):
        self.lib = Library()
        self.lib.add_book("ISBN1", "Book 1", "Author 1")
        self.lib.add_book("ISBN2", "Book 2", "Author 2")
        self.lib.add_book("ISBN3", "Book 3", "Author 3")
        self.lib.add_book("ISBN4", "Book 4", "Author 4")
        self.lib.register_member("MEM1", "Member 1")

    def test_add_book_and_register_member(self):
        """Test 1: Verify books and members can be registered correctly."""
        print("\n\t[Scenario]: Registering 'Member 1' and adding 'Book 1'")
        self.assertIn("ISBN1", self.lib.books)
        self.assertIn("MEM1", self.lib.members)
        print("\t[Result]: Member 'MEM1' and Book 'ISBN1' found in system.")

    def test_checkout_book_success(self):
        """Test 2: Verify a member can successfully checkout an available book."""
        print("\n\t[Scenario]: MEM1 checking out ISBN1")
        self.lib.checkout_book("MEM1", "ISBN1")
        self.assertFalse(self.lib.books["ISBN1"].is_available)
        self.assertIn("ISBN1", self.lib.members["MEM1"].borrowed_books)
        print(f"\t[Result]: ISBN1 checked out. Available: {self.lib.books['ISBN1'].is_available}")

    def test_checkout_book_not_found(self):
        """Test 3: Verify error when attempting to checkout a non-existent book."""
        print("\n\t[Scenario]: MEM1 attempting to checkout non-existent ISBN999")
        with self.assertRaises(BookNotFoundException):
            self.lib.checkout_book("MEM1", "ISBN999")
        print("\t[Result]: Caught expected BookNotFoundException")

    def test_checkout_member_not_found(self):
        """Test 4: Verify error when an unregistered member attempts checkout."""
        print("\n\t[Scenario]: Unknown 'MEM999' attempting to checkout ISBN1")
        with self.assertRaises(MemberNotFoundException):
            self.lib.checkout_book("MEM999", "ISBN1")
        print("\t[Result]: Caught expected MemberNotFoundException")

    def test_checkout_book_already_borrowed(self):
        """Test 5: Verify error when attempting to checkout an already borrowed book."""
        print("\n\t[Scenario]: MEM1 borrows ISBN1. Then MEM2 tries to borrow ISBN1.")
        self.lib.checkout_book("MEM1", "ISBN1")
        self.lib.register_member("MEM2", "Member 2")
        with self.assertRaises(BookNotAvailableException):
            self.lib.checkout_book("MEM2", "ISBN1")
        print("\t[Result]: Caught expected BookNotAvailableException on second attempt")

    def test_checkout_limit_exceeded(self):
        """Test 6: Verify checkout is blocked when member exceeds 3-book limit."""
        print("\n\t[Scenario]: MEM1 borrows 3 books (ISBN1-3). Attempts to borrow ISBN4.")
        self.lib.checkout_book("MEM1", "ISBN1")
        self.lib.checkout_book("MEM1", "ISBN2")
        self.lib.checkout_book("MEM1", "ISBN3")
        with self.assertRaises(CheckoutLimitExceededException):
            self.lib.checkout_book("MEM1", "ISBN4")
        print("\t[Result]: Caught expected CheckoutLimitExceededException on 4th book")

    def test_return_book(self):
        """Test 7: Verify book return process marks book available and updates history."""
        print("\n\t[Scenario]: MEM1 borrows and returns ISBN1.")
        self.lib.checkout_book("MEM1", "ISBN1")
        self.lib.return_book("MEM1", "ISBN1")
        self.assertTrue(self.lib.books["ISBN1"].is_available)
        self.assertNotIn("ISBN1", self.lib.members["MEM1"].borrowed_books)
        # Check history
        history = self.lib.get_member_borrowing_history("MEM1")
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]['isbn'], "ISBN1")
        print("\t[Result]: Book returned. History updated with 1 record.")

    def test_fine_calculation_overdue(self):
        """Test 8: Verify fines are calculated correctly ($0.50/day) for overdue books."""
        print("\n\t[Scenario]: Simulating 10 days overdue for ISBN1.")
        self.lib.checkout_book("MEM1", "ISBN1")
        # Manipulate due date to be 10 days ago
        self.lib.members["MEM1"].borrowed_books["ISBN1"]['due_date'] = date.today() - timedelta(days=10)
        
        # Calculate fine (should be 10 * 0.50 = 5.0)
        fine = self.lib.calculate_fine("MEM1")
        self.assertEqual(fine, 5.0)
        print(f"\t[Result]: Calculated fine: ${fine} (Expected: $5.0)")

    def test_return_overdue_book_applies_fine(self):
        """Test 9: Verify returning an overdue book applies the fine to member balance."""
        print("\n\t[Scenario]: Returning book 4 days late.")
        self.lib.checkout_book("MEM1", "ISBN1")
        # Manipulate due date to be 4 days ago
        self.lib.members["MEM1"].borrowed_books["ISBN1"]['due_date'] = date.today() - timedelta(days=4)
        
        self.lib.return_book("MEM1", "ISBN1")
        self.assertEqual(self.lib.members["MEM1"].fine_balance, 2.0) # 4 * 0.50
        print(f"\t[Result]: Member final balance: ${self.lib.members['MEM1'].fine_balance} (Expected: $2.0)")

    def test_checkout_blocked_by_fines(self):
        """Test 10: Verify checkout is blocked if unpaid fines exceed $10."""
        print("\n\t[Scenario]: Setting user Fine Balance to $11.00. Attempting checkout.")
        # Set member fine balance to $11
        self.lib.members["MEM1"].fine_balance = 11.0
        with self.assertRaises(FineLimitExceededException):
            self.lib.checkout_book("MEM1", "ISBN1")
        print("\t[Result]: Caught FineLimitExceededException (Balance > $10)")

    def test_due_date_calculation(self):
        """Test 11: Verify due date is correctly set to 14 days from checkout."""
        print("\n\t[Scenario]: Checking due date upon checkout.")
        self.lib.checkout_book("MEM1", "ISBN1")
        loan_info = self.lib.members["MEM1"].borrowed_books["ISBN1"]
        expected_due_date = date.today() + timedelta(days=14)
        self.assertEqual(loan_info['due_date'], expected_due_date)
        print(f"\t[Result]: Due Date set to {expected_due_date} (+14 days)")

    def test_checkout_blocked_by_accrued_fines(self):
        """Test 12: Verify checkout is blocked by accrued (unpaid) fines on active loans."""
        print("\n\t[Scenario]: User has current book 21 days overdue. Attempting 2nd checkout.")
        self.lib.checkout_book("MEM1", "ISBN1")
        
        # Simulate time passing so the book is VERY overdue
        # Fine rate is 0.50. To exceed $10, we need > 20 days overdue.
        # Let's make it 21 days overdue.
        # Due date = Today - 21 days
        self.lib.members["MEM1"].borrowed_books["ISBN1"]['due_date'] = date.today() - timedelta(days=21)
        
        # Try to borrow a 2nd book. Should fail because pending fines > $10
        with self.assertRaises(FineLimitExceededException):
            self.lib.checkout_book("MEM1", "ISBN2")
        print("\t[Result]: Caught FineLimitExceededException due to accrued fines")

    def test_checkout_fine_boundary_exact_10(self):
        """Test 13: Verify user CAN borrow if fines are exactly $10.00 (Boundary Check)."""
        print("\n\t[Scenario]: Setting Fine Balance to exactly $10.00. Attempting checkout.")
        # Rule 4: "Over $10" means exactly $10 should still allow checkout
        self.lib.members["MEM1"].fine_balance = 10.0
        # Should NOT raise exception
        self.lib.checkout_book("MEM1", "ISBN1")
        self.assertIn("ISBN1", self.lib.members["MEM1"].borrowed_books)
        print("\t[Result]: Checkout successful (Rule is > 10, not >= 10)")

    def test_return_book_not_borrowed(self):
        """Test 14: Verify error when user attempts to return a book they didn't borrow."""
        print("\n\t[Scenario]: MEM1 tries to return ISBN2 (which they never borrowed).")
        # Alice tries to return a book she nominally didn't borrow
        # Ensure 'ISBN2' exists in library but not borrowed by MEM1
        with self.assertRaises(Exception) as context:
             self.lib.return_book("MEM1", "ISBN2")
        self.assertIn("does not have book", str(context.exception))
        print("\t[Result]: Caught Expected Exception: 'does not have book'")

    def test_return_duplicate_book(self):
        """Test 15: Verify error when user attempts to return the same book twice."""
        print("\n\t[Scenario]: MEM1 returns ISBN1 twice.")
        # Borrow once
        self.lib.checkout_book("MEM1", "ISBN1")
        # Return once (Success)
        self.lib.return_book("MEM1", "ISBN1")
        # Return again (Should Fail)
        with self.assertRaises(Exception):
            self.lib.return_book("MEM1", "ISBN1")
        print("\t[Result]: Caught Exception on duplicate return")

    def test_return_nonexistent_book(self):
        """Test 16: Verify error when returning a book ISBN that does not exist in library."""
        print("\n\t[Scenario]: MEM1 tries to return invalid ISBN_FAKE.")
        # Returning a book that doesn't exist in the library at all
        with self.assertRaises(BookNotFoundException):
            self.lib.return_book("MEM1", "ISBN_FAKE")
        print("\t[Result]: Caught BookNotFoundException")

class CustomTextTestResult(unittest.TextTestResult):
    def startTest(self, test):
        # Suppress default printing of test name by calling the GRANDPARENT class directly
        # bypassing TextTestResult.startTest which prints output.
        unittest.TestResult.startTest(self, test)

    def addSuccess(self, test):
        unittest.TestResult.addSuccess(self, test)
        self.print_result("PASSED", test)

    def addFailure(self, test, err):
        unittest.TestResult.addFailure(self, test, err)
        self.print_result("FAILED", test)

    def addError(self, test, err):
        unittest.TestResult.addError(self, test, err)
        self.print_result("ERROR", test)

    def print_result(self, status, test):
        doc = test._testMethodDoc
        if doc:
            # Extract just the first line of the docstring
            scenario = doc.strip().split('\n')[0]
        else:
            scenario = str(test)
        
        # Format: [PASSED] Test N: Description
        self.stream.writeln(f"[{status}] {scenario}")
        self.stream.flush()

class CustomTextTestRunner(unittest.TextTestRunner):
    resultclass = CustomTextTestResult

if __name__ == "__main__":
    # Use verbosity=2 to ensure our result class receives 'showAll=True', 
    # though we override the printing behavior.
    runner = CustomTextTestRunner(verbosity=2)
    unittest.main(testRunner=runner)
