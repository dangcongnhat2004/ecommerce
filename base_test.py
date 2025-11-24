import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class BaseTest(unittest.TestCase):
    """Base class chứa setup/teardown và helper methods"""
    
    @classmethod
    def setUpClass(cls):
        """Khởi tạo driver một lần cho toàn bộ test class"""
        cls.driver = webdriver.Chrome()
        cls.driver.maximize_window()
        cls.driver.implicitly_wait(10)
        cls.base_url = "https://www.saucedemo.com/"
        cls.wait = WebDriverWait(cls.driver, 10)
        
    def setUp(self):
        """Chạy trước mỗi test case - load lại trang chủ"""
        self.driver.get(self.base_url)
        
    def login(self, username="standard_user", password="secret_sauce"):
        """Helper method để đăng nhập"""
        self.driver.find_element(By.ID, "user-name").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()
        time.sleep(1)
        
    def add_product_to_cart(self, product_id):
        """Helper method để thêm sản phẩm vào giỏ"""
        self.driver.find_element(By.CSS_SELECTOR, f"[data-test='{product_id}']").click()
        
    def go_to_cart(self):
        """Helper method để vào trang giỏ hàng"""
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        
    def get_cart_badge_count(self):
        """Lấy số lượng sản phẩm từ badge giỏ hàng"""
        try:
            return self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
        except:
            return "0"
    
    @classmethod
    def tearDownClass(cls):
        """Đóng browser sau khi chạy hết test"""
        cls.driver.quit()