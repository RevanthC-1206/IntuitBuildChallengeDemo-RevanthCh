# Order Processing Application

## Overview

This application processes order data from a text file, performs calculations for totals and discounts, and generates a formatted invoice summary. It is designed to handle large datasets and includes robust error handling for malformed or invalid records.

## Features

- **Data Parsing**: Reads pipe-delimited records (`OrderID|CustomerName|ProductName|Quantity|UnitPrice|OrderDate`).
- **Validation**: Identifies and logs invalid records (incorrect fields, negative numbers, bad date formats) without stopping execution.
- **Business Logic**:
  - Calculates line totals (Quantity × Unit Price).
  - Applies a **10% discount** for orders where the gross total exceeds **$500**.
- **Reporting**: Generates a grouped summary by customer and a grand total footer.

## File Structure

- `process_orders.py`: Main application script.
- `assignment_2_orders_input.txt`: Input data file containing order records.
- `orders_summary.txt`: Generated report output.
- `orders_errors.log`: Log file for any skipped or malformed records.
- `test_process_orders.py`: Unit test suite.

## How to Run

### Prerequisite

- Python 3.x installed.

### Execution

Run the script from the command line:

```bash
python process_orders.py
```

Upon success, you will see:

```text
Processing complete. Summary written to orders_summary.txt
Errors (if any) written to orders_errors.log
```

## Running Tests

To verify the logic and error handling, run the included test suite:

```bash
python test_process_orders.py
```

## Input Format

The input file (`assignment_2_orders_input.txt`) expects pipe-separated values:

```text
ORD001|John Smith|Laptop|2|999.99|2024-03-15
ORD002|Jane Doe|Mouse|5|19.99|2024-03-16
```

## Output Format

The `orders_summary.txt` report arranges data in aligned columns:

```text
Customer Name        | Orders | Items  | Gross Total  | Discount   | Net Total
---------------------------------------------------------------------------------
Jane Doe             | 1      | 5      | $99.95       | $0.00      | $99.95
John Smith           | 1      | 2      | $1999.98     | $199.99    | $1799.99
---------------------------------------------------------------------------------
GRAND TOTAL          | 2      | 7      | $2099.93     | $199.99    | $1899.94
```

## Error Handling

The application logs specific issues to `orders_errors.log` instead of crashing. Handled cases include:

- Empty files
- Missing required fields (Customer, Product)
- Non-numeric or negative quantities/prices
- Invalid date formats (e.g., `2024-13-45`)
- Malformed lines (incorrect number of delimiters)
