import unittest
import os
import process_orders
# Import the function and class to test
from process_orders import parse_and_process_orders

class TestOrderProcessing(unittest.TestCase):
    def setUp(self):
        """Set up test environment before each test."""
        # Define test filenames
        self.test_input = 'test_orders_input.txt'
        self.test_output = 'test_orders_summary.txt'
        self.test_error = 'test_orders_errors.log'
        
        # Override the filenames in the main script so it uses our test files
        # instead of the real assignment files
        process_orders.INPUT_FILE = self.test_input
        process_orders.OUTPUT_FILE = self.test_output
        process_orders.ERROR_FILE = self.test_error

    def tearDown(self):
        """Clean up files after each test."""
        for f in [self.test_input, self.test_output, self.test_error]:
            if os.path.exists(f):
                # os.remove(f)
                pass

    def create_dummy_data(self):
        """Creates a sample input file with known data."""
        with open(self.test_input, 'w') as f:
            # Case 1: Standard Order (No Discount)
            # 2 qty * $100 = $200.00 Gross. (< $500, so $0 discount). Net: $200.00
            f.write("ORD001|TestUserA|Item1|2|100.00|2024-01-01\n")
            
            # Case 2: Large Order (With Discount)
            # 1 qty * $600 = $600.00 Gross. (> $500, so 10% discount = $60.00). Net: $540.00
            f.write("ORD002|TestUserA|Item2|1|600.00|2024-01-02\n")
            
            # Case 3: Edge Case - Negative Quantity (Should be logged as error)
            f.write("ORD003|TestUserB|Item3|-5|10.00|2024-01-05\n")
            
            # Case 4: Edge Case - Invalid Date (Should be logged as error)
            f.write("ORD004|TestUserB|Item4|1|10.00|2024-13-40\n")

            # Case 5: Edge Case - Missing Name (Should be logged as error)
            f.write("ORD005||Item5|1|10.00|2024-01-05\n")

    def test_calculation_logic(self):
        """Test if totals and discounts are calculated correctly."""
        self.create_dummy_data()
        
        # Run the processing
        parse_and_process_orders()
        
        # Check if output file exists
        self.assertTrue(os.path.exists(self.test_output), "Summary file was not created")
        
        with open(self.test_output, 'r') as f:
            content = f.read()
            
            # CHECK MATH for TestUserA:
            # Total Orders: 2
            # Total Items: 3 (2 + 1)
            # Gross Total: $800.00 ($200 + $600)
            # Discount: $60.00
            # Net Total: $740.00 ($800 - $60)
            
            # We look for the user's row in the text file
            self.assertIn("TestUserA", content)
            
            # We verify the specific financial numbers appear in the output
            # Note: f-strings format to 2 decimal places in the main script
            self.assertIn("$800.00", content) # Gross
            self.assertIn("$60.00", content)  # Discount
            self.assertIn("$740.00", content) # Net

    def test_error_handling(self):
        """Test if malformed records are correctly logged to error file."""
        self.create_dummy_data()
        
        parse_and_process_orders()
        
        self.assertTrue(os.path.exists(self.test_error), "Error log was not created")
        
        with open(self.test_error, 'r') as f:
            errors = f.read()
            
            # Verify specific error messages exist
            # Note: The script logs "Invalid quantity '-5'", not the internal "Negative quantity" exception text
            self.assertIn("Invalid quantity '-5'", errors)
            self.assertIn("Invalid date format", errors)
            self.assertIn("Missing customer", errors)

    def test_empty_file_handling(self):
        """Test handling of completely empty files."""
        # Create empty file
        open(self.test_input, 'w').close()
        
        # Capture stdout to check for the print statement
        # (Optional, but good for completeness)
        parse_and_process_orders()
        
        # Ensure it didn't crash and didn't generate a summary report for empty data
        # Note: Your script currently prints an error and returns, 
        # so specific output files might not be created or might be empty.
        # We just want to ensure it runs without uncaught exceptions.
        pass

if __name__ == '__main__':
    unittest.main()
