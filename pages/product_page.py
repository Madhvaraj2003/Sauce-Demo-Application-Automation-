# pages/product_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProductPage:
    INVENTORY_ITEM = (By.CLASS_NAME, "inventory_item")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def get_all_products(self):
        self.wait.until(EC.presence_of_all_elements_located(self.INVENTORY_ITEM))
        products = []
        items = self.driver.find_elements(*self.INVENTORY_ITEM)
        for item in items:
            try:
                name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
                price = item.find_element(By.CLASS_NAME, "inventory_item_price").text
                products.append({"name": name, "price": price})
            except:
                continue
        return products

    def add_products_by_names(self, names):
        for name in names:
            xpath = f"//div[@class='inventory_item']//div[text()='{name}']/ancestor::div[@class='inventory_item']//button[contains(@class,'btn_inventory')]"
            add_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            add_btn.click()

    def get_cart_count(self):
        try:
            badge = self.driver.find_element(*self.CART_BADGE)
            return int(badge.text.strip())
        except:
            return 0

    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_ICON)).click()
