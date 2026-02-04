# Library Management System

A Python-based Library Management System designed to handle book checkouts, returns, fine calculations, and member management. This project demonstrates robust object-oriented design, business rule enforcement, and comprehensive unit testing.

## Features & Business Rules

1.  **Book Management**: Add books with ISBN, Title, and Author.
2.  **Member Registration**: Register library members.
3.  **Borrowing Rules**:
    - **Limit**: Members can borrow a maximum of **3 books** at a time.
    - **Loan Period**: Books are due **14 days** from the checkout date.
    - **Restrictions**: Members cannot borrow books if:
      - They have unpaid fines exceeding **$10.00**.
      - They have _accrued_ fines on currently borrowed books that push their total liability over $10.00.
4.  **Returns & Fines**:
    - **Fine Rate**: **$0.50** per day for overdue books.
    - Fines are calculated upon return based on the difference between the return date and the due date.
5.  **History Tracking**: Maintains a log of all borrowing activities, including due dates, return dates, and fines incurred.

## Project Structure

```text
library_system/
├── src/
│   ├── main.py                 # Entry point / Demo simulation
│   ├── models/                 # Data classes (Book, Member)
│   ├── services/               # Core logic (Library class)
│   └── exceptions/             # Custom exception classes
└── tests/
    └── test_library.py         # Unit tests with custom scenario reporting
```

## Getting Started

### Prerequisites

- Python 3.x (Standard library only, no external dependencies required).

### Running the Description Logic

The `main.py` file contains a demonstration script that simulates a user borrowing books, hitting limits, and returning a book late.

```bash
python library_system/src/main.py
```

**Expected Output:**

- Registers members and books.
- Checks out books successfully.
- Demonstrates blocking the 4th book (Limit Reached).
- Simulates a "future return" (Feb 10th) to demonstrate fine calculation ($1.50).
- Prints borrowing history.

## Running Tests

The project includes a comprehensive test suite using Python's `unittest` framework. A custom test runner is implemented to provide clear, scenario-based output in the terminal.

```bash
python library_system/tests/test_library.py
```

### Test Coverage (16 Scenarios)

The test suite covers the following edge cases and business rules:

1.  **Registration**: Verify books/members are added correctly.
2.  **Checkout**: Successful checkout flow.
3.  **Non-existent Items**: Error handling for invalid ISBNs/Member IDs.
4.  **Availability**: Preventing checkout of already-borrowed books.
5.  **Book Limits**: Blocking checkout > 3 books.
6.  **Return Logic**: Updating availability and history.
7.  **Fine Logic**: Correct calculation ($0.50 \* days overdue).
8.  **Fine Application**: Updating member balance upon return.
9.  **Blocking by Fine**: Preventing checkout if historical fines > $10.
10. **Blocking by Accrued Fine**: Preventing checkout if current overdue books generate > $10 liability.
11. **Boundary Values**: Allowed to borrow if fines are exactly $10.00.
12. **Defensive Coding**: Error handling for duplicate returns or returning books not owned.

**Sample Test Output:**

```text
[PASSED] Test 1: Verify books and members can be registered correctly.
[PASSED] Test 2: Verify a member can successfully checkout an available book.
...
[PASSED] Test 10: Verify checkout is blocked if unpaid fines exceed $10.
```

## Development History

This project was built following these steps:

1.  **Core Architecture**: Structure created with models, services, and exceptions.
2.  **Logic Implementation**: Implemented `Library` service with enforcement of loan periods and limits.
3.  **Refactoring**: Logic for `return_book` updated to support simulated future dates for accurate fine testing.
4.  **Testing**: Implemented a robust test suite covering 16 edge cases.
5.  **Optimization**: Cleaned up code, minimized comments, and enhanced terminal output for clarity.



