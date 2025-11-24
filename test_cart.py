from base_test import BaseTest
from selenium.webdriver.common.by import By
import time

class TestCart(BaseTest):
    """Test suite cho chức năng giỏ hàng"""
    
    def test_08_add_single_product(self):
        """Thêm một sản phẩm vào giỏ hàng"""
        print("\n=== Test 08: Thêm một sản phẩm vào giỏ hàng ===")
        self.login()
        
        # Thêm sản phẩm
        self.add_product_to_cart("add-to-cart-sauce-labs-backpack")
        
        # Xác minh số lượng trên badge
        cart_badge = self.get_cart_badge_count()
        self.assertEqual(cart_badge, "1")
        print(f"✓ Số lượng trong giỏ: {cart_badge}")
        
        # Vào trang giỏ hàng
        self.go_to_cart()
        
        # Kiểm tra sản phẩm có hiển thị
        product_name = self.driver.find_element(By.CLASS_NAME, "inventory_item_name").text
        self.assertEqual(product_name, "Sauce Labs Backpack")
        print(f"✓ Sản phẩm trong giỏ: {product_name}")
        
    def test_09_add_multiple_products(self):
        """Thêm nhiều sản phẩm khác nhau"""
        print("\n=== Test 09: Thêm nhiều sản phẩm ===")
        self.login()
        
        # Thêm 3 sản phẩm
        products = [
            "add-to-cart-sauce-labs-backpack",
            "add-to-cart-sauce-labs-bike-light",
            "add-to-cart-sauce-labs-bolt-t-shirt"
        ]
        
        for product in products:
            self.add_product_to_cart(product)
            time.sleep(0.5)
        
        # Xác minh số lượng
        cart_badge = self.get_cart_badge_count()
        self.assertEqual(cart_badge, "3")
        print(f"✓ Đã thêm {cart_badge} sản phẩm vào giỏ")
        
        # Vào giỏ hàng và kiểm tra
        self.go_to_cart()
        items = self.driver.find_elements(By.CLASS_NAME, "cart_item")
        self.assertEqual(len(items), 3)
        print(f"✓ Giỏ hàng có {len(items)} sản phẩm")
    
    def test_10_remove_from_cart(self):
        """Xóa sản phẩm khỏi giỏ hàng"""
        print("\n=== Test 10: Xóa sản phẩm khỏi giỏ hàng ===")
        self.login()
        
        # Thêm sản phẩm
        self.add_product_to_cart("add-to-cart-sauce-labs-backpack")
        
        # Vào giỏ hàng
        self.go_to_cart()
        
        # Xóa sản phẩm
        self.driver.find_element(By.CSS_SELECTOR, "[data-test='remove-sauce-labs-backpack']").click()
        
        # Xác minh giỏ hàng trống
        cart_items = self.driver.find_elements(By.CLASS_NAME, "cart_item")
        self.assertEqual(len(cart_items), 0)
        
        # Xác minh badge không còn hiển thị
        cart_badges = self.driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        self.assertEqual(len(cart_badges), 0)
        print("✓ Giỏ hàng đã trống")
        
    def test_11_remove_from_product_page(self):
        """Xóa sản phẩm trực tiếp từ trang danh mục"""
        print("\n=== Test 11: Xóa từ trang danh mục ===")
        self.login()
        
        # Thêm sản phẩm
        self.add_product_to_cart("add-to-cart-sauce-labs-backpack")
        cart_badge = self.get_cart_badge_count()
        self.assertEqual(cart_badge, "1")
        
        # Xóa trực tiếp từ trang danh mục
        self.driver.find_element(By.CSS_SELECTOR, "[data-test='remove-sauce-labs-backpack']").click()
        
        # Xác minh badge không còn
        cart_badges = self.driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        self.assertEqual(len(cart_badges), 0)
        print("✓ Đã xóa sản phẩm từ trang danh mục")