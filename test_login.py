from base_test import BaseTest
from selenium.webdriver.common.by import By

class TestLogin(BaseTest):
    """Test suite cho chức năng đăng nhập"""
    
    def test_01_login_success(self):
        """Đăng nhập thành công với thông tin hợp lệ"""
        print("\n=== Test 01: Đăng nhập thành công ===")
        self.login()
        
        self.assertTrue(self.driver.current_url.endswith("/inventory.html"))
        print("✓ Đăng nhập thành công")
        
    def test_02_login_invalid_password(self):
        """Đăng nhập thất bại với password không hợp lệ"""
        print("\n=== Test 02: Đăng nhập với password sai ===")
        self.login("standard_user", "wrong_password")
        
        error_msg = self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
        self.assertIn("Username and password do not match", error_msg)
        print(f"✓ Hiển thị lỗi: {error_msg}")
        
    def test_03_login_invalid_username(self):
        """Đăng nhập thất bại với username không hợp lệ"""
        print("\n=== Test 03: Đăng nhập với username sai ===")
        self.login("invalid_user", "secret_sauce")
        
        error_msg = self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
        self.assertIn("Username and password do not match", error_msg)
        print(f"✓ Hiển thị lỗi: {error_msg}")
        
    def test_04_login_invalid_both(self):
        """Đăng nhập thất bại với cả username và password không hợp lệ"""
        print("\n=== Test 04: Đăng nhập với cả hai sai ===")
        self.login("invalid_user", "wrong_password")
        
        error_msg = self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
        self.assertIn("Username and password do not match", error_msg)
        print(f"✓ Hiển thị lỗi: {error_msg}")
        
    def test_05_login_empty_username(self):
        """Đăng nhập với username để trống"""
        print("\n=== Test 05: Username để trống ===")
        self.login("", "secret_sauce")
        
        error_msg = self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
        self.assertIn("Username is required", error_msg)
        print(f"✓ Hiển thị lỗi: {error_msg}")
        
    def test_06_login_empty_password(self):
        """Đăng nhập với password để trống"""
        print("\n=== Test 06: Password để trống ===")
        self.login("standard_user", "")
        
        error_msg = self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
        self.assertIn("Password is required", error_msg)
        print(f"✓ Hiển thị lỗi: {error_msg}")
        
    def test_07_login_empty_both(self):
        """Đăng nhập với cả hai trường để trống"""
        print("\n=== Test 07: Cả hai trường để trống ===")
        self.login("", "")
        
        error_msg = self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
        self.assertIn("Username is required", error_msg)
        print(f"✓ Hiển thị lỗi: {error_msg}")