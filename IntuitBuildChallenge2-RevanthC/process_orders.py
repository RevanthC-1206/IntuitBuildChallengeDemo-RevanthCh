import sys
import os
from datetime import datetime
from collections import defaultdict

# Configuration
INPUT_FILE = 'assignment_2_orders_input1.txt'
OUTPUT_FILE = 'orders_summary.txt'
ERROR_FILE = 'orders_errors.log'
DATE_FORMAT = '%Y-%m-%d'

class CustomerStats:
    def __init__(self):
        self.order_count = 0
        self.total_items = 0
        self.gross_total = 0.0
        self.discount_amount = 0.0
        self.net_total = 0.0

def parse_and_process_orders():
    if not os.path.exists(INPUT_FILE):
        print(f"Error: Input file '{INPUT_FILE}' not found.")
        return

    # Check for empty file
    if os.path.getsize(INPUT_FILE) == 0:
        print(f"Error: Input file '{INPUT_FILE}' is empty.")
        return

    customer_data = defaultdict(CustomerStats)
    grand_total_items = 0
    grand_gross_total = 0.0
    grand_discount_total = 0.0
    grand_net_total = 0.0
    grand_order_count = 0

    with open(INPUT_FILE, 'r', encoding='utf-8') as infile, \
         open(ERROR_FILE, 'w', encoding='utf-8') as errfile:
        
        for line_num, line in enumerate(infile, 1):
            line = line.strip()
            if not line:
                continue

            parts = line.split('|')
            
            # Validate field count
            if len(parts) != 6:
                errfile.write(f"Line {line_num}: Malformed record (incorrect number of fields): {line}\n")
                continue

            order_id, customer_name, product_name, quantity_str, unit_price_str, order_date_str = parts

            # Validate required fields
            if not customer_name.strip() or not product_name.strip():
                errfile.write(f"Line {line_num}: Missing customer or product name: {line}\n")
                continue

            # Validate Quantity
            try:
                quantity = int(quantity_str)
                if quantity < 0:
                    raise ValueError("Negative quantity")
            except ValueError:
                errfile.write(f"Line {line_num}: Invalid quantity '{quantity_str}': {line}\n")
                continue

            # Validate Unit Price
            try:
                unit_price = float(unit_price_str)
                if unit_price < 0:
                    raise ValueError("Negative unit price")
            except ValueError:
                errfile.write(f"Line {line_num}: Invalid unit price '{unit_price_str}': {line}\n")
                continue

            # Validate Date Format
            try:
                datetime.strptime(order_date_str, DATE_FORMAT)
            except ValueError:
                errfile.write(f"Line {line_num}: Invalid date format '{order_date_str}': {line}\n")
                continue

            # Calculations
            line_total_gross = quantity * unit_price
            discount = 0.0
            
            # Apply 10% discount for orders with line totals over $500
            if line_total_gross > 500:
                discount = line_total_gross * 0.10
            
            line_total_net = line_total_gross - discount

            # Aggregation
            stats = customer_data[customer_name]
            stats.order_count += 1
            stats.total_items += quantity
            stats.gross_total += line_total_gross
            stats.discount_amount += discount
            stats.net_total += line_total_net

            # Grand Totals
            grand_order_count += 1
            grand_total_items += quantity
            grand_gross_total += line_total_gross
            grand_discount_total += discount
            grand_net_total += line_total_net

    # Generate Report
    generate_report(customer_data, grand_order_count, grand_total_items, grand_gross_total, grand_discount_total, grand_net_total)

def generate_report(customer_data, g_orders, g_items, g_gross, g_discount, g_net):
    # Sort customers by name
    sorted_customers = sorted(customer_data.keys())

    # Header and Formatting
    header = f"{'Customer Name':<20} | {'Orders':<6} | {'Items':<6} | {'Gross Total':<12} | {'Discount':<10} | {'Net Total':<12}"
    separator = "-" * len(header)
    
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as outfile:
        outfile.write(header + "\n")
        outfile.write(separator + "\n")

        for customer in sorted_customers:
            stats = customer_data[customer]
            line = (f"{customer:<20} | "
                    f"{stats.order_count:<6} | "
                    f"{stats.total_items:<6} | "
                    f"${stats.gross_total:<11.2f} | "
                    f"${stats.discount_amount:<9.2f} | "
                    f"${stats.net_total:<11.2f}")
            outfile.write(line + "\n")

        outfile.write(separator + "\n")
        # Grand Total Row
        grand_line = (f"{'GRAND TOTAL':<20} | "
                      f"{g_orders:<6} | "
                      f"{g_items:<6} | "
                      f"${g_gross:<11.2f} | "
                      f"${g_discount:<9.2f} | "
                      f"${g_net:<11.2f}")
        outfile.write(grand_line + "\n")

    print(f"Processing complete. Summary written to {OUTPUT_FILE}")
    print(f"Errors (if any) written to {ERROR_FILE}")

if __name__ == "__main__":
    parse_and_process_orders()
