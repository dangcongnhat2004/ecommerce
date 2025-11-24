import unittest
from test_login import TestLogin
from test_cart import TestCart
from test_sorting import TestSorting
from test_checkout import TestCheckout

if __name__ == "__main__":
    # Tạo test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Thêm các test class theo thứ tự
    suite.addTests(loader.loadTestsFromTestCase(TestLogin))
    suite.addTests(loader.loadTestsFromTestCase(TestCart))
    suite.addTests(loader.loadTestsFromTestCase(TestSorting))
    suite.addTests(loader.loadTestsFromTestCase(TestCheckout))
    
    # Chạy test
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)