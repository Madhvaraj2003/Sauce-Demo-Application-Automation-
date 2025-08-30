# =============================================================================
# CART PAGE - PAGE OBJECT MODEL IMPLEMENTATION
# =============================================================================
# Enhanced cart page implementation for comprehensive cart validation
# Supports Test Case 7: Validate product details inside the cart
# =============================================================================

import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

# Configure logging
logger = logging.getLogger(__name__)

class CartPage(BasePage):
    """
    Cart Page Object Model for SauceDemo application.
    
    This class provides methods to interact with cart page elements
    and validate cart contents for Test Case 7.
    """
    
    # =============================================================================
    # CART PAGE LOCATORS
    # =============================================================================
    
    # Cart container and items
    CART_CONTENTS = (By.ID, "cart_contents_container")
    CART_LIST = (By.CLASS_NAME, "cart_list")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    
    # Cart item details
    CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEM_DESC = (By.CLASS_NAME, "inventory_item_desc")
    CART_ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    CART_QUANTITY = (By.CLASS_NAME, "cart_quantity")
    
    # Cart item actions
    REMOVE_BUTTON = (By.XPATH, ".//button[contains(@id, 'remove')]")
    
    # Cart navigation
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    
    # Cart header
    CART_HEADER = (By.CLASS_NAME, "title")
    
    def __init__(self, driver, timeout=10):
        """
        Initialize CartPage with WebDriver instance.
        
        Args:
            driver: WebDriver instance
            timeout: Default timeout for explicit waits
        """
        super().__init__(driver)
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)
        logger.info("CartPage initialized")
    
    # =============================================================================
    # CART NAVIGATION METHODS
    # =============================================================================
    
    def navigate_to_cart(self):
        """
        Navigate to cart page by clicking cart icon.
        
        Returns:
            bool: True if navigation successful, False otherwise
        """
        try:
            logger.info("Navigating to cart page")
            
            # Click cart icon
            cart_icon = self.wait.until(
                EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
            )
            cart_icon.click()
            
            # Wait for cart page to load
            self.wait.until(
                lambda driver: "cart.html" in driver.current_url
            )
            
            # Verify cart page loaded
            self.wait.until(
                EC.presence_of_element_located(self.CART_CONTENTS)
            )
            
            logger.info("Successfully navigated to cart page")
            return True
            
        except Exception as e:
            logger.error(f"Failed to navigate to cart page: {str(e)}")
            return False
    
    def is_on_cart_page(self):
        """
        Verify if currently on cart page.
        
        Returns:
            bool: True if on cart page, False otherwise
        """
        try:
            current_url = self.driver.current_url
            is_cart_page = "cart.html" in current_url
            
            if is_cart_page:
                # Also verify cart header is present
                cart_header = self.wait.until(
                    EC.presence_of_element_located(self.CART_HEADER)
                )
                header_text = cart_header.text.lower()
                is_cart_page = "your cart" in header_text or "cart" in header_text
            
            logger.info(f"Cart page verification: {is_cart_page}")
            return is_cart_page
            
        except Exception as e:
            logger.error(f"Error verifying cart page: {str(e)}")
            return False
    
    # =============================================================================
    # CART CONTENT VALIDATION METHODS
    # =============================================================================
    
    def get_cart_items_count(self):
        """
        Get the number of items in cart.
        
        Returns:
            int: Number of items in cart
        """
        try:
            cart_items = self.driver.find_elements(*self.CART_ITEMS)
            count = len(cart_items)
            logger.info(f"Cart contains {count} items")
            return count
            
        except Exception as e:
            logger.error(f"Error getting cart items count: {str(e)}")
            return 0
    
    def is_cart_empty(self):
        """
        Check if cart is empty.
        
        Returns:
            bool: True if cart is empty, False otherwise
        """
        try:
            cart_items = self.driver.find_elements(*self.CART_ITEMS)
            is_empty = len(cart_items) == 0
            logger.info(f"Cart empty status: {is_empty}")
            return is_empty
            
        except Exception as e:
            logger.error(f"Error checking if cart is empty: {str(e)}")
            return True
    
    def fetch_cart_products(self):
        """
        Fetch basic cart product information (name and price only).
        
        Returns:
            list: List of dictionaries containing product name and price
        """
        try:
            logger.info("Fetching basic cart product information")
            
            # Wait for cart items to be present
            self.wait.until(EC.presence_of_all_elements_located(self.CART_ITEMS))
            cart_items = self.driver.find_elements(*self.CART_ITEMS)
            
            products_data = []
            
            for index, item in enumerate(cart_items, 1):
                try:
                    # Extract product name
                    name_element = item.find_element(*self.CART_ITEM_NAME)
                    product_name = name_element.text
                    
                    # Extract product price
                    price_element = item.find_element(*self.CART_ITEM_PRICE)
                    product_price = price_element.text
                    
                    product_data = {
                        "name": product_name,
                        "price": product_price
                    }
                    
                    products_data.append(product_data)
                    logger.info(f"Cart Item {index}: {product_name} - {product_price}")
                    
                except Exception as e:
                    logger.warning(f"Error extracting data for cart item {index}: {str(e)}")
                    continue
            
            logger.info(f"Successfully fetched {len(products_data)} cart products")
            return products_data
            
        except Exception as e:
            logger.error(f"Error fetching cart products: {str(e)}")
            return []
    
    def fetch_detailed_cart_products(self):
        """
        Fetch comprehensive cart product details including all available information.
        
        Returns:
            list: List of dictionaries containing detailed product information
        """
        try:
            logger.info("Fetching detailed cart product information")
            
            # Wait for cart items to be present
            self.wait.until(EC.presence_of_all_elements_located(self.CART_ITEMS))
            cart_items = self.driver.find_elements(*self.CART_ITEMS)
            
            detailed_products_data = []
            
            for index, item in enumerate(cart_items, 1):
                try:
                    # Extract product name
                    name_element = item.find_element(*self.CART_ITEM_NAME)
                    product_name = name_element.text
                    
                    # Extract product description
                    try:
                        desc_element = item.find_element(*self.CART_ITEM_DESC)
                        product_description = desc_element.text
                    except:
                        product_description = "No description available"
                    
                    # Extract product price
                    price_element = item.find_element(*self.CART_ITEM_PRICE)
                    product_price = price_element.text
                    
                    # Extract quantity
                    try:
                        quantity_element = item.find_element(*self.CART_QUANTITY)
                        product_quantity = quantity_element.text
                    except:
                        product_quantity = "1"  # Default quantity
                    
                    # Extract remove button ID for identification
                    try:
                        remove_button = item.find_element(*self.REMOVE_BUTTON)
                        remove_button_id = remove_button.get_attribute("id")
                    except:
                        remove_button_id = "No remove button found"
                    
                    # Create comprehensive product data
                    detailed_product_data = {
                        "index": index,
                        "name": product_name,
                        "description": product_description,
                        "price": product_price,
                        "quantity": product_quantity,
                        "remove_button_id": remove_button_id
                    }
                    
                    detailed_products_data.append(detailed_product_data)
                    
                    logger.info(f"Detailed Cart Item {index}:")
                    logger.info(f"  - Name: {product_name}")
                    logger.info(f"  - Description: {product_description}")
                    logger.info(f"  - Price: {product_price}")
                    logger.info(f"  - Quantity: {product_quantity}")
                    logger.info(f"  - Remove Button ID: {remove_button_id}")
                    
                except Exception as e:
                    logger.warning(f"Error extracting detailed data for cart item {index}: {str(e)}")
                    continue
            
            logger.info(f"Successfully fetched detailed information for {len(detailed_products_data)} cart products")
            return detailed_products_data
            
        except Exception as e:
            logger.error(f"Error fetching detailed cart products: {str(e)}")
            return []
    
    # =============================================================================
    # CART VALIDATION METHODS
    # =============================================================================
    
    def validate_cart_item_details(self, expected_products):
        """
        Validate that cart items match expected product details.
        
        Args:
            expected_products (list): List of expected product dictionaries
            
        Returns:
            dict: Validation results with detailed comparison
        """
        try:
            logger.info("Starting cart item details validation")
            
            # Fetch actual cart products
            actual_products = self.fetch_detailed_cart_products()
            
            validation_results = {
                "is_valid": True,
                "expected_count": len(expected_products),
                "actual_count": len(actual_products),
                "count_match": len(expected_products) == len(actual_products),
                "item_matches": [],
                "missing_items": [],
                "extra_items": [],
                "validation_details": []
            }
            
            # Validate item count
            if not validation_results["count_match"]:
                validation_results["is_valid"] = False
                logger.warning(f"Item count mismatch: Expected {validation_results['expected_count']}, Got {validation_results['actual_count']}")
            
            # Create sets for comparison
            expected_names = {product.get("name", "") for product in expected_products}
            actual_names = {product.get("name", "") for product in actual_products}
            
            # Find missing and extra items
            validation_results["missing_items"] = list(expected_names - actual_names)
            validation_results["extra_items"] = list(actual_names - expected_names)
            
            # Validate individual items
            for expected_product in expected_products:
                expected_name = expected_product.get("name", "")
                expected_price = expected_product.get("price", "")
                
                # Find matching actual product
                matching_actual = None
                for actual_product in actual_products:
                    if actual_product.get("name", "") == expected_name:
                        matching_actual = actual_product
                        break
                
                item_validation = {
                    "expected_name": expected_name,
                    "expected_price": expected_price,
                    "found": matching_actual is not None,
                    "name_match": False,
                    "price_match": False,
                    "details": {}
                }
                
                if matching_actual:
                    actual_name = matching_actual.get("name", "")
                    actual_price = matching_actual.get("price", "")
                    
                    item_validation["name_match"] = expected_name == actual_name
                    item_validation["price_match"] = expected_price == actual_price
                    item_validation["details"] = {
                        "actual_name": actual_name,
                        "actual_price": actual_price,
                        "actual_description": matching_actual.get("description", ""),
                        "actual_quantity": matching_actual.get("quantity", ""),
                        "remove_button_id": matching_actual.get("remove_button_id", "")
                    }
                    
                    if not (item_validation["name_match"] and item_validation["price_match"]):
                        validation_results["is_valid"] = False
                        logger.warning(f"Item details mismatch for {expected_name}")
                else:
                    validation_results["is_valid"] = False
                    logger.warning(f"Expected item not found in cart: {expected_name}")
                
                validation_results["item_matches"].append(item_validation)
            
            # Log validation summary
            if validation_results["is_valid"]:
                logger.info("✓ Cart item details validation PASSED")
            else:
                logger.error("✗ Cart item details validation FAILED")
            
            return validation_results
            
        except Exception as e:
            logger.error(f"Error during cart validation: {str(e)}")
            return {
                "is_valid": False,
                "error": str(e),
                "expected_count": len(expected_products) if expected_products else 0,
                "actual_count": 0
            }
    
    # =============================================================================
    # CART ACTION METHODS
    # =============================================================================
    
    def continue_shopping(self):
        """
        Click continue shopping button to return to inventory.
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            logger.info("Clicking continue shopping button")
            
            continue_button = self.wait.until(
                EC.element_to_be_clickable(self.CONTINUE_SHOPPING_BUTTON)
            )
            continue_button.click()
            
            # Wait for inventory page to load
            self.wait.until(
                lambda driver: "inventory.html" in driver.current_url
            )
            
            logger.info("Successfully returned to inventory page")
            return True
            
        except Exception as e:
            logger.error(f"Error clicking continue shopping: {str(e)}")
            return False
    
    def proceed_to_checkout(self):
        """
        Click checkout button to proceed to checkout.
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            logger.info("Clicking checkout button")
            
            checkout_button = self.wait.until(
                EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
            )
            checkout_button.click()
            
            # Wait for checkout page to load
            self.wait.until(
                lambda driver: "checkout" in driver.current_url
            )
            
            logger.info("Successfully navigated to checkout page")
            return True
            
        except Exception as e:
            logger.error(f"Error proceeding to checkout: {str(e)}")
            return False
