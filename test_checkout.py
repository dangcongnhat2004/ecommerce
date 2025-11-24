from base_test import BaseTest
from selenium.webdriver.common.by import By

class TestCheckout(BaseTest):
    """Test suite cho quy trình thanh toán"""
    
    def test_16_checkout_success(self):
        """Quy trình thanh toán thành công"""
        print("\n=== Test 16: Thanh toán thành công ===")
        self.login()
        
        # Thêm sản phẩm
        self.add_product_to_cart("add-to-cart-sauce-labs-backpack")
        self.add_product_to_cart("add-to-cart-sauce-labs-bike-light")
        
        # Vào giỏ hàng
        self.go_to_cart()
        
        # Checkout
        self.driver.find_element(By.ID, "checkout").click()
        
        # Điền thông tin
        self.driver.find_element(By.ID, "first-name").send_keys("Nguyen")
        self.driver.find_element(By.ID, "last-name").send_keys("Van A")
        self.driver.find_element(By.ID, "postal-code").send_keys("70000")
        
        # Continue
        self.driver.find_element(By.ID, "continue").click()
        
        # Kiểm tra trang Overview
        items = self.driver.find_elements(By.CLASS_NAME, "cart_item")
        self.assertEqual(len(items), 2)
        print(f"✓ Overview hiển thị {len(items)} sản phẩm")
        
        # Kiểm tra tổng tiền hiển thị
        total = self.driver.find_element(By.CLASS_NAME, "summary_total_label").text
        self.assertIn("Total:", total)
        print(f"✓ {total}")
        
        # Finish
        self.driver.find_element(By.ID, "finish").click()
        
        # Xác minh thông báo thành công
        success_msg = self.driver.find_element(By.CLASS_NAME, "complete-header").text
        self.assertEqual(success_msg, "Thank you for your order!")
        print(f"✓ {success_msg}")
        
    def test_17_checkout_empty_firstname(self):
        """Thanh toán với First Name để trống"""
        print("\n=== Test 17: First Name để trống ===")
        self.login()
        
        # Thêm sản phẩm và vào checkout
        self.add_product_to_cart("add-to-cart-sauce-labs-backpack")
        self.go_to_cart()
        self.driver.find_element(By.ID, "checkout").click()
        
        # Chỉ điền Last Name và Postal Code
        self.driver.find_element(By.ID, "last-name").send_keys("Van A")
        self.driver.find_element(By.ID, "postal-code").send_keys("70000")
        self.driver.find_element(By.ID, "continue").click()
        
        # Xác minh lỗi
        error_msg = self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
        self.assertIn("First Name is required", error_msg)
        print(f"✓ Hiển thị lỗi: {error_msg}")
        
    def test_18_checkout_empty_lastname(self):
        """Thanh toán với Last Name để trống"""
        print("\n=== Test 18: Last Name để trống ===")
        self.login()
        
        self.add_product_to_cart("add-to-cart-sauce-labs-backpack")
        self.go_to_cart()
        self.driver.find_element(By.ID, "checkout").click()
        
        self.driver.find_element(By.ID, "first-name").send_keys("Nguyen")
        self.driver.find_element(By.ID, "postal-code").send_keys("70000")
        self.driver.find_element(By.ID, "continue").click()
        
        error_msg = self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
        self.assertIn("Last Name is required", error_msg)
        print(f"✓ Hiển thị lỗi: {error_msg}")
        
    def test_19_checkout_empty_postalcode(self):
        """Thanh toán với Postal Code để trống"""
        print("\n=== Test 19: Postal Code để trống ===")
        self.login()
        
        self.add_product_to_cart("add-to-cart-sauce-labs-backpack")
        self.go_to_cart()
        self.driver.find_element(By.ID, "checkout").click()
        
        self.driver.find_element(By.ID, "first-name").send_keys("Nguyen")
        self.driver.find_element(By.ID, "last-name").send_keys("Van A")
        self.driver.find_element(By.ID, "continue").click()
        
        error_msg = self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
        self.assertIn("Postal Code is required", error_msg)
        print(f"✓ Hiển thị lỗi: {error_msg}")
        
    def test_20_checkout_all_fields_empty(self):
        """Thanh toán với tất cả trường để trống"""
        print("\n=== Test 20: Tất cả trường để trống ===")
        self.login()
        
        self.add_product_to_cart("add-to-cart-sauce-labs-backpack")
        self.go_to_cart()
        self.driver.find_element(By.ID, "checkout").click()
        self.driver.find_element(By.ID, "continue").click()
        
        error_msg = self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
        self.assertIn("First Name is required", error_msg)
        print(f"✓ Hiển thị lỗi: {error_msg}")