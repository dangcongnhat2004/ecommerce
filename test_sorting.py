from base_test import BaseTest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

class TestSorting(BaseTest):
    """Test suite cho chức năng sắp xếp"""
    
    def test_12_sort_by_name_az(self):
        """Sắp xếp theo tên A-Z"""
        print("\n=== Test 12: Sắp xếp theo tên A-Z ===")
        self.login()
        
        # Chọn sắp xếp A-Z
        sort_dropdown = Select(self.driver.find_element(By.CLASS_NAME, "product_sort_container"))
        sort_dropdown.select_by_value("az")
        time.sleep(1)
        
        # Lấy danh sách tên sản phẩm
        product_names = [elem.text for elem in self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")]
        
        # Xác minh thứ tự
        sorted_names = sorted(product_names)
        self.assertEqual(product_names, sorted_names)
        print(f"✓ Sắp xếp đúng: {product_names[:3]}...")
        
    def test_13_sort_by_name_za(self):
        """Sắp xếp theo tên Z-A"""
        print("\n=== Test 13: Sắp xếp theo tên Z-A ===")
        self.login()
        
        # Chọn sắp xếp Z-A
        sort_dropdown = Select(self.driver.find_element(By.CLASS_NAME, "product_sort_container"))
        sort_dropdown.select_by_value("za")
        time.sleep(1)
        
        # Lấy danh sách tên sản phẩm
        product_names = [elem.text for elem in self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")]
        
        # Xác minh thứ tự
        sorted_names = sorted(product_names, reverse=True)
        self.assertEqual(product_names, sorted_names)
        print(f"✓ Sắp xếp đúng: {product_names[:3]}...")
        
    def test_14_sort_by_price_low_high(self):
        """Sắp xếp theo giá thấp-cao"""
        print("\n=== Test 14: Sắp xếp theo giá thấp-cao ===")
        self.login()
        
        # Chọn sắp xếp giá thấp-cao
        sort_dropdown = Select(self.driver.find_element(By.CLASS_NAME, "product_sort_container"))
        sort_dropdown.select_by_value("lohi")
        time.sleep(1)
        
        # Lấy danh sách giá
        price_elements = self.driver.find_elements(By.CLASS_NAME, "inventory_item_price")
        prices = [float(elem.text.replace("$", "")) for elem in price_elements]
        
        # Xác minh thứ tự
        sorted_prices = sorted(prices)
        self.assertEqual(prices, sorted_prices)
        print(f"✓ Giá sắp xếp đúng: {prices}")
        
    def test_15_sort_by_price_high_low(self):
        """Sắp xếp theo giá cao-thấp"""
        print("\n=== Test 15: Sắp xếp theo giá cao-thấp ===")
        self.login()
        
        # Chọn sắp xếp giá cao-thấp
        sort_dropdown = Select(self.driver.find_element(By.CLASS_NAME, "product_sort_container"))
        sort_dropdown.select_by_value("hilo")
        time.sleep(1)
        
        # Lấy danh sách giá
        price_elements = self.driver.find_elements(By.CLASS_NAME, "inventory_item_price")
        prices = [float(elem.text.replace("$", "")) for elem in price_elements]
        
        # Xác minh thứ tự
        sorted_prices = sorted(prices, reverse=True)
        self.assertEqual(prices, sorted_prices)
        print(f"✓ Giá sắp xếp đúng: {prices}")