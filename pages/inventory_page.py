# =============================================================================
# INVENTORY PAGE CLASS - Page Object Model for SauceDemo Inventory Page
# =============================================================================
# This file contains the InventoryPage class which handles all interactions
# with the SauceDemo inventory/products page (https://www.saucedemo.com/inventory.html).
# It includes methods for product interactions, cart operations, and navigation.
# =============================================================================

__test__ = False  # Prevent pytest from collecting this class as a test

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from pages.base_page import BasePage
import logging

class InventoryPage(BasePage):
    """
    Page Object Model class for SauceDemo Inventory Page.
    
    This class inherits from BasePage and provides specific functionality
    for interacting with the inventory page elements and performing product operations.
    It handles product selection, cart operations, and page navigation.
    """
    
    def __init__(self, driver):
        """
        Initialize the InventoryPage with WebDriver instance.
        
        Args:
            driver: WebDriver instance for browser automation
        """
        super().__init__(driver)  # Initialize parent BasePage class
        self.wait = WebDriverWait(driver, 10)
        self.logger = logging.getLogger(__name__)

        # =============================================================================
        # PAGE ELEMENT LOCATORS
        # =============================================================================
        # All locators for elements on the inventory page
        # Using tuple format (By.TYPE, "locator_value") for consistency
        # =============================================================================
        
        # Page identification elements
        self.page_title = (By.CSS_SELECTOR, ".title")
        self.inventory_container = (By.CSS_SELECTOR, ".inventory_container")
        self.inventory_list = (By.CSS_SELECTOR, ".inventory_list")
        
        # Product elements
        self.inventory_items = (By.CSS_SELECTOR, ".inventory_item")
        self.product_names = (By.CSS_SELECTOR, ".inventory_item_name")
        self.product_descriptions = (By.CSS_SELECTOR, ".inventory_item_desc")
        self.product_prices = (By.CSS_SELECTOR, ".inventory_item_price")
        self.product_images = (By.CSS_SELECTOR, ".inventory_item_img")
        
        # Add to cart buttons
        self.add_to_cart_buttons = (By.CSS_SELECTOR, "button[id*='add-to-cart']")
        self.remove_buttons = (By.CSS_SELECTOR, "button[id*='remove']")
        
        # Navigation elements
        self.shopping_cart_link = (By.CSS_SELECTOR, ".shopping_cart_link")
        self.shopping_cart_badge = (By.CSS_SELECTOR, ".shopping_cart_badge")
        self.menu_button = (By.ID, "react-burger-menu-btn")
        
        # Menu items
        self.menu_items_container = (By.CSS_SELECTOR, ".bm-item-list")
        self.reset_app_state_link = (By.ID, "reset_sidebar_link")
        self.logout_link = (By.ID, "logout_sidebar_link")
        self.all_items_link = (By.ID, "inventory_sidebar_link")
        self.about_link = (By.ID, "about_sidebar_link")
        
        # Sorting and filtering
        self.product_sort_dropdown = (By.CSS_SELECTOR, ".product_sort_container")
        self.sort_dropdown_select = (By.CSS_SELECTOR, "select.product_sort_container")
        self.sort_options = (By.CSS_SELECTOR, "select.product_sort_container option")
        
        # Footer elements
        self.footer = (By.CSS_SELECTOR, ".footer")

    def is_inventory_page_loaded(self):
        """
        Check if the inventory page is properly loaded.
        
        This method validates that we're on the inventory page by checking
        for key elements that should be present.
        
        Returns:
            bool: True if inventory page is loaded, False otherwise
        """
        try:
            # Wait for key elements to be visible
            page_title_visible = self.is_element_visible(self.page_title, timeout=10)
            inventory_container_visible = self.is_element_visible(self.inventory_container, timeout=5)
            
            if page_title_visible and inventory_container_visible:
                # Verify the page title contains "Products"
                title_text = self.get_text(self.page_title)
                if "Products" in title_text:
                    self.logger.info("Inventory page loaded successfully")
                    return True
                else:
                    self.logger.error(f"Unexpected page title: {title_text}")
                    return False
            else:
                self.logger.error("Key inventory page elements not found")
                return False
                
        except Exception as e:
            self.logger.error(f"Error checking inventory page load: {str(e)}")
            return False

    def get_product_count(self):
        """
        Get the total number of products displayed on the inventory page.
        
        Returns:
            int: Number of products found, 0 if none found
        """
        try:
            # Wait for inventory items to be present
            self.wait.until(EC.presence_of_all_elements_located(self.inventory_items))
            
            # Get all product elements
            products = self.driver.find_elements(*self.inventory_items)
            product_count = len(products)
            
            self.logger.info(f"Found {product_count} products on inventory page")
            return product_count
            
        except TimeoutException:
            self.logger.error("No products found on inventory page")
            return 0
        except Exception as e:
            self.logger.error(f"Error getting product count: {str(e)}")
            return 0

    def get_all_product_names(self):
        """
        Get all product names displayed on the inventory page.
        
        Returns:
            list: List of product names, empty list if none found
        """
        try:
            # Wait for product names to be visible
            self.wait.until(EC.visibility_of_all_elements_located(self.product_names))
            
            # Get all product name elements
            name_elements = self.driver.find_elements(*self.product_names)
            product_names = [element.text for element in name_elements]
            
            self.logger.info(f"Retrieved {len(product_names)} product names")
            return product_names
            
        except TimeoutException:
            self.logger.error("Product names not found")
            return []
        except Exception as e:
            self.logger.error(f"Error getting product names: {str(e)}")
            return []

    def add_product_to_cart_by_name(self, product_name):
        """
        Add a specific product to cart by its name.
        
        Args:
            product_name (str): Name of the product to add to cart
            
        Returns:
            bool: True if product added successfully, False otherwise
        """
        try:
            # Wait for inventory items to be loaded
            self.wait.until(EC.visibility_of_all_elements_located(self.inventory_items))
            
            # Get all inventory items
            inventory_items = self.driver.find_elements(*self.inventory_items)
            
            for item in inventory_items:
                try:
                    # Find the product name within this item
                    name_element = item.find_element(By.CSS_SELECTOR, ".inventory_item_name")
                    if name_element.text == product_name:
                        # Find the add to cart button within this item
                        add_button = item.find_element(By.CSS_SELECTOR, "button[id*='add-to-cart']")
                        
                        # Click the add to cart button
                        add_button.click()
                        
                        self.logger.info(f"Successfully added '{product_name}' to cart")
                        return True
                        
                except Exception as e:
                    self.logger.debug(f"Error checking item: {str(e)}")
                    continue
            
            self.logger.error(f"Product '{product_name}' not found in inventory")
            return False
            
        except TimeoutException:
            self.logger.error("Inventory items not loaded")
            return False
        except Exception as e:
            self.logger.error(f"Error adding product to cart: {str(e)}")
            return False

    def get_cart_item_count(self):
        """
        Get the number of items currently in the shopping cart.
        
        Returns:
            int: Number of items in cart, 0 if cart is empty
        """
        try:
            # Check if cart badge is visible (indicates items in cart)
            if self.is_element_visible(self.shopping_cart_badge, timeout=3):
                badge_text = self.get_text(self.shopping_cart_badge)
                cart_count = int(badge_text) if badge_text.isdigit() else 0
                self.logger.info(f"Cart contains {cart_count} items")
                return cart_count
            else:
                self.logger.info("Cart is empty (no badge visible)")
                return 0
                
        except Exception as e:
            self.logger.error(f"Error getting cart item count: {str(e)}")
            return 0

    def click_shopping_cart(self):
        """
        Click on the shopping cart icon to navigate to cart page.
        
        Returns:
            bool: True if cart clicked successfully, False otherwise
        """
        try:
            # Wait for shopping cart link to be clickable
            cart_link = self.wait.until(EC.element_to_be_clickable(self.shopping_cart_link))
            cart_link.click()
            
            # Wait for navigation to cart page
            self.wait.until(lambda driver: "cart.html" in driver.current_url)
            
            self.logger.info("Successfully navigated to shopping cart")
            return True
            
        except TimeoutException:
            self.logger.error("Shopping cart not clickable or navigation failed")
            return False
        except Exception as e:
            self.logger.error(f"Error clicking shopping cart: {str(e)}")
            return False

    def open_menu(self):
        """
        Open the hamburger menu for navigation options.
        
        Returns:
            bool: True if menu opened successfully, False otherwise
        """
        try:
            # Wait for menu button to be clickable
            menu_btn = self.wait.until(EC.element_to_be_clickable(self.menu_button))
            menu_btn.click()
            
            # Wait for menu to open (check for menu items)
            menu_items_locator = (By.CSS_SELECTOR, ".bm-item-list")
            self.wait.until(EC.visibility_of_element_located(menu_items_locator))
            
            self.logger.info("Successfully opened navigation menu")
            return True
            
        except TimeoutException:
            self.logger.error("Menu button not clickable or menu did not open")
            return False
        except Exception as e:
            self.logger.error(f"Error opening menu: {str(e)}")
            return False

    def logout(self):
        """
        Logout from the application using the menu.
        
        Returns:
            bool: True if logout successful, False otherwise
        """
        try:
            # Check if menu is already open, if not, open it
            logout_link = (By.ID, "logout_sidebar_link")
            
            # Try to find logout link first (menu might already be open)
            try:
                logout_element = WebDriverWait(self.driver, 2).until(
                    EC.element_to_be_clickable(logout_link)
                )
                self.logger.info("Menu already open, logout link found")
            except TimeoutException:
                # Menu not open, need to open it
                self.logger.info("Menu not open, opening menu first")
                if not self.open_menu():
                    return False
                
                # Now find the logout link
                logout_element = self.wait.until(EC.element_to_be_clickable(logout_link))
            
            # Click logout link
            logout_element.click()
            
            # Wait for redirect to login page
            self.wait.until(lambda driver: driver.current_url == "https://www.saucedemo.com/")
            
            self.logger.info("Successfully logged out")
            return True
            
        except TimeoutException:
            self.logger.error("Logout failed - elements not found or navigation failed")
            return False
        except Exception as e:
            self.logger.error(f"Error during logout: {str(e)}")
            return False

    def reset_app_state(self):
        """
        Reset the application state using the menu option.
        This should clear all cart items and return the app to its default state.
        
        Returns:
            bool: True if reset successful, False otherwise
        """
        try:
            # Check if menu is already open, if not, open it
            reset_link = self.reset_app_state_link
            
            # Try to find reset link first (menu might already be open)
            try:
                reset_element = WebDriverWait(self.driver, 2).until(
                    EC.element_to_be_clickable(reset_link)
                )
                self.logger.info("Menu already open, reset app state link found")
            except TimeoutException:
                # Menu not open, need to open it
                self.logger.info("Menu not open, opening menu first")
                if not self.open_menu():
                    return False
                
                # Now find the reset link
                reset_element = self.wait.until(EC.element_to_be_clickable(reset_link))
            
            # Click reset app state link
            reset_element.click()
            
            # Wait a moment for the reset to take effect
            self.wait.until(lambda driver: True)  # Small wait for reset to process
            
            self.logger.info("Successfully reset app state")
            return True
            
        except TimeoutException:
            self.logger.error("Reset app state failed - elements not found")
            return False
        except Exception as e:
            self.logger.error(f"Error during reset app state: {str(e)}")
            return False

    def close_menu(self):
        """
        Close the hamburger menu if it's open.
        
        Returns:
            bool: True if menu closed successfully, False otherwise
        """
        try:
            # Check if menu is open by looking for the close button
            close_button = (By.ID, "react-burger-cross-btn")
            
            try:
                close_element = WebDriverWait(self.driver, 2).until(
                    EC.element_to_be_clickable(close_button)
                )
                close_element.click()
                
                # Wait for menu to close
                self.wait.until(EC.invisibility_of_element_located(self.menu_items_container))
                
                self.logger.info("Successfully closed navigation menu")
                return True
                
            except TimeoutException:
                # Menu might already be closed
                self.logger.info("Menu already closed or close button not found")
                return True
                
        except Exception as e:
            self.logger.error(f"Error closing menu: {str(e)}")
            return False

    def get_app_state_info(self):
        """
        Get current application state information for validation.
        
        Returns:
            dict: Dictionary containing current app state information
        """
        try:
            app_state = {
                'cart_count': self.get_cart_item_count(),
                'products_in_cart': [],
                'current_url': self.driver.current_url,
                'page_title': self.driver.title,
                'sort_option': None,
                'menu_open': False
            }
            
            # Check if any products have "Remove" buttons (indicating they're in cart)
            try:
                remove_buttons = self.driver.find_elements(*self.remove_buttons)
                for button in remove_buttons:
                    if button.is_displayed():
                        # Extract product name from button ID
                        button_id = button.get_attribute('id')
                        if 'remove-' in button_id:
                            product_name = button_id.replace('remove-', '').replace('-', ' ').title()
                            app_state['products_in_cart'].append(product_name)
            except Exception:
                pass
            
            # Get current sort option
            try:
                current_sort = self.get_current_sort_option()
                app_state['sort_option'] = current_sort.get('text', 'Default')
            except Exception:
                app_state['sort_option'] = 'Default'
            
            # Check if menu is open
            try:
                menu_container = self.driver.find_element(*self.menu_items_container)
                app_state['menu_open'] = menu_container.is_displayed()
            except Exception:
                app_state['menu_open'] = False
            
            self.logger.info(f"Current app state: {app_state}")
            return app_state
            
        except Exception as e:
            self.logger.error(f"Error getting app state info: {str(e)}")
            return {
                'cart_count': 0,
                'products_in_cart': [],
                'current_url': self.driver.current_url,
                'page_title': self.driver.title,
                'sort_option': 'Default',
                'menu_open': False
            }

    def validate_inventory_page_elements(self):
        """
        Validate that all expected elements are present on the inventory page.
        
        Returns:
            dict: Dictionary with validation results for each element
        """
        validation_results = {
            'page_title': False,
            'inventory_container': False,
            'inventory_list': False,
            'products_present': False,
            'shopping_cart': False,
            'menu_button': False
        }
        
        try:
            # Check page title
            validation_results['page_title'] = self.is_element_visible(self.page_title, timeout=5)
            
            # Check inventory container
            validation_results['inventory_container'] = self.is_element_visible(self.inventory_container, timeout=5)
            
            # Check inventory list
            validation_results['inventory_list'] = self.is_element_visible(self.inventory_list, timeout=5)
            
            # Check if products are present
            validation_results['products_present'] = self.get_product_count() > 0
            
            # Check shopping cart
            validation_results['shopping_cart'] = self.is_element_visible(self.shopping_cart_link, timeout=5)
            
            # Check menu button
            validation_results['menu_button'] = self.is_element_visible(self.menu_button, timeout=5)
            
            self.logger.info(f"Inventory page validation results: {validation_results}")
            return validation_results
            
        except Exception as e:
            self.logger.error(f"Error during inventory page validation: {str(e)}")
            return validation_results

    # =============================================================================
    # SORTING FUNCTIONALITY METHODS
    # =============================================================================
    # Methods for handling product sorting functionality on the inventory page
    # =============================================================================

    def get_available_sort_options(self):
        """
        Get all available sorting options from the sort dropdown.
        
        Returns:
            list: List of dictionaries containing sort option details
                  [{'value': 'option_value', 'text': 'Option Text'}, ...]
        """
        try:
            # Wait for sort dropdown to be present
            self.wait.until(EC.presence_of_element_located(self.sort_dropdown_select))
            
            # Get all option elements
            option_elements = self.driver.find_elements(*self.sort_options)
            sort_options = []
            
            for option in option_elements:
                option_data = {
                    'value': option.get_attribute('value'),
                    'text': option.text
                }
                sort_options.append(option_data)
            
            self.logger.info(f"Found {len(sort_options)} sort options: {[opt['text'] for opt in sort_options]}")
            return sort_options
            
        except TimeoutException:
            self.logger.error("Sort dropdown not found")
            return []
        except Exception as e:
            self.logger.error(f"Error getting sort options: {str(e)}")
            return []

    def get_current_sort_option(self):
        """
        Get the currently selected sort option.
        
        Returns:
            dict: Dictionary with current sort option details
                  {'value': 'option_value', 'text': 'Option Text'}
        """
        try:
            from selenium.webdriver.support.ui import Select
            
            # Wait for sort dropdown to be present
            dropdown_element = self.wait.until(EC.presence_of_element_located(self.sort_dropdown_select))
            
            # Create Select object
            select = Select(dropdown_element)
            selected_option = select.first_selected_option
            
            current_sort = {
                'value': selected_option.get_attribute('value'),
                'text': selected_option.text
            }
            
            self.logger.info(f"Current sort option: {current_sort['text']}")
            return current_sort
            
        except TimeoutException:
            self.logger.error("Sort dropdown not found")
            return {}
        except Exception as e:
            self.logger.error(f"Error getting current sort option: {str(e)}")
            return {}

    def select_sort_option_by_value(self, sort_value):
        """
        Select a sort option by its value attribute.
        
        Args:
            sort_value (str): Value attribute of the sort option to select
                             (e.g., 'az', 'za', 'lohi', 'hilo')
        
        Returns:
            bool: True if sort option selected successfully, False otherwise
        """
        try:
            from selenium.webdriver.support.ui import Select
            
            # Wait for sort dropdown to be present and clickable
            dropdown_element = self.wait.until(EC.element_to_be_clickable(self.sort_dropdown_select))
            
            # Create Select object
            select = Select(dropdown_element)
            
            # Select by value
            select.select_by_value(sort_value)
            
            # Wait for page to update after sorting
            self.wait.until(lambda driver: self.get_current_sort_option()['value'] == sort_value)
            
            self.logger.info(f"Successfully selected sort option: {sort_value}")
            return True
            
        except TimeoutException:
            self.logger.error(f"Failed to select sort option: {sort_value}")
            return False
        except Exception as e:
            self.logger.error(f"Error selecting sort option: {str(e)}")
            return False

    def select_sort_option_by_text(self, sort_text):
        """
        Select a sort option by its visible text.
        
        Args:
            sort_text (str): Visible text of the sort option to select
                            (e.g., 'Name (A to Z)', 'Price (low to high)')
        
        Returns:
            bool: True if sort option selected successfully, False otherwise
        """
        try:
            from selenium.webdriver.support.ui import Select
            
            # Wait for sort dropdown to be present and clickable
            dropdown_element = self.wait.until(EC.element_to_be_clickable(self.sort_dropdown_select))
            
            # Create Select object
            select = Select(dropdown_element)
            
            # Select by visible text
            select.select_by_visible_text(sort_text)
            
            # Wait for page to update after sorting
            self.wait.until(lambda driver: self.get_current_sort_option()['text'] == sort_text)
            
            self.logger.info(f"Successfully selected sort option: {sort_text}")
            return True
            
        except TimeoutException:
            self.logger.error(f"Failed to select sort option: {sort_text}")
            return False
        except Exception as e:
            self.logger.error(f"Error selecting sort option: {str(e)}")
            return False

    def get_all_product_details(self):
        """
        Get detailed information about all products currently displayed.
        
        Returns:
            list: List of dictionaries containing product details
                  [{'name': 'Product Name', 'price': '$XX.XX', 'description': 'Description'}, ...]
        """
        try:
            # Wait for products to be visible
            self.wait.until(EC.visibility_of_all_elements_located(self.inventory_items))
            
            # Get all product elements
            product_elements = self.driver.find_elements(*self.inventory_items)
            products_data = []
            
            for index, product in enumerate(product_elements, 1):
                try:
                    # Extract product details from each product element
                    name_element = product.find_element(By.CSS_SELECTOR, ".inventory_item_name")
                    price_element = product.find_element(By.CSS_SELECTOR, ".inventory_item_price")
                    desc_element = product.find_element(By.CSS_SELECTOR, ".inventory_item_desc")
                    
                    product_data = {
                        'index': index,
                        'name': name_element.text,
                        'price': price_element.text,
                        'description': desc_element.text,
                        'price_numeric': self._extract_numeric_price(price_element.text)
                    }
                    products_data.append(product_data)
                    
                except Exception as e:
                    self.logger.warning(f"Error extracting details for product {index}: {str(e)}")
                    continue
            
            self.logger.info(f"Retrieved details for {len(products_data)} products")
            return products_data
            
        except TimeoutException:
            self.logger.error("Products not found or not visible")
            return []
        except Exception as e:
            self.logger.error(f"Error getting product details: {str(e)}")
            return []

    def _extract_numeric_price(self, price_text):
        """
        Extract numeric value from price text for sorting comparison.
        
        Args:
            price_text (str): Price text like '$29.99'
        
        Returns:
            float: Numeric price value, 0.0 if extraction fails
        """
        try:
            import re
            # Extract numeric value from price text (e.g., '$29.99' -> 29.99)
            numeric_match = re.search(r'[\d.]+', price_text)
            if numeric_match:
                return float(numeric_match.group())
            else:
                return 0.0
        except Exception:
            return 0.0

    def verify_sort_order(self, sort_type):
        """
        Verify that products are sorted according to the specified sort type.
        
        Args:
            sort_type (str): Type of sorting to verify
                           ('name_asc', 'name_desc', 'price_asc', 'price_desc')
        
        Returns:
            dict: Verification results with details
                  {'is_sorted': bool, 'details': str, 'products': list}
        """
        try:
            # Get all product details
            products = self.get_all_product_details()
            
            if not products:
                return {
                    'is_sorted': False,
                    'details': 'No products found to verify sorting',
                    'products': []
                }
            
            # Extract the relevant data for sorting verification
            if sort_type in ['name_asc', 'name_desc']:
                sort_data = [product['name'] for product in products]
                sort_key = 'name'
            elif sort_type in ['price_asc', 'price_desc']:
                sort_data = [product['price_numeric'] for product in products]
                sort_key = 'price'
            else:
                return {
                    'is_sorted': False,
                    'details': f'Unknown sort type: {sort_type}',
                    'products': products
                }
            
            # Check if data is sorted correctly
            if sort_type.endswith('_asc'):
                is_sorted = sort_data == sorted(sort_data)
                expected_order = 'ascending'
            else:  # sort_type.endswith('_desc')
                is_sorted = sort_data == sorted(sort_data, reverse=True)
                expected_order = 'descending'
            
            details = f"Products are {'correctly' if is_sorted else 'incorrectly'} sorted by {sort_key} in {expected_order} order"
            
            self.logger.info(f"Sort verification: {details}")
            
            return {
                'is_sorted': is_sorted,
                'details': details,
                'products': products,
                'sort_data': sort_data,
                'expected_order': expected_order
            }
            
        except Exception as e:
            self.logger.error(f"Error verifying sort order: {str(e)}")
            return {
                'is_sorted': False,
                'details': f'Error during sort verification: {str(e)}',
                'products': []
            }

    def sort_and_verify(self, sort_option, expected_sort_type):
        """
        Sort products by the specified option and verify the sorting is correct.
        
        Args:
            sort_option (str): Sort option to select (by text or value)
            expected_sort_type (str): Expected sort type for verification
                                    ('name_asc', 'name_desc', 'price_asc', 'price_desc')
        
        Returns:
            dict: Complete sorting operation results
                  {'success': bool, 'sort_applied': bool, 'verification': dict}
        """
        try:
            self.logger.info(f"Starting sort operation: {sort_option}")
            
            # Get products before sorting for comparison
            products_before = self.get_all_product_details()
            
            # Apply sorting (try by text first, then by value)
            sort_applied = False
            if self.select_sort_option_by_text(sort_option):
                sort_applied = True
            elif self.select_sort_option_by_value(sort_option):
                sort_applied = True
            
            if not sort_applied:
                return {
                    'success': False,
                    'sort_applied': False,
                    'verification': {},
                    'error': f'Failed to apply sort option: {sort_option}'
                }
            
            # Wait for sorting to complete by checking if product order has changed
            self.wait.until(lambda driver: len(self.get_all_product_details()) > 0)
            
            # Get products after sorting
            products_after = self.get_all_product_details()
            
            # Verify sorting
            verification_result = self.verify_sort_order(expected_sort_type)
            
            result = {
                'success': sort_applied and verification_result['is_sorted'],
                'sort_applied': sort_applied,
                'verification': verification_result,
                'products_before': products_before,
                'products_after': products_after
            }
            
            self.logger.info(f"Sort operation completed: Success={result['success']}")
            return result
            
        except Exception as e:
            self.logger.error(f"Error during sort and verify operation: {str(e)}")
            return {
                'success': False,
                'sort_applied': False,
                'verification': {},
                'error': str(e)
            }

    def get_all_product_prices(self):
        """
        Get all product prices from the inventory page.
        
        Returns:
            list: List of price strings (e.g., ['$29.99', '$9.99', ...])
        """
        try:
            # Wait for products to be visible
            self.wait.until(EC.visibility_of_all_elements_located(self.inventory_items))
            
            # Get all price elements
            price_elements = self.driver.find_elements(*self.product_prices)
            prices = [element.text for element in price_elements]
            
            self.logger.info(f"Retrieved {len(prices)} product prices")
            return prices
            
        except TimeoutException:
            self.logger.error("Product prices not found")
            return []
        except Exception as e:
            self.logger.error(f"Error getting product prices: {str(e)}")
            return []

    def is_cart_icon_visible(self):
        """
        Check if the shopping cart icon is visible on the page.
        
        Returns:
            bool: True if cart icon is visible, False otherwise
        """
        try:
            cart_icon = self.driver.find_element(*self.shopping_cart_link)
            is_visible = cart_icon.is_displayed()
            self.logger.info(f"Cart icon visibility: {is_visible}")
            return is_visible
        except Exception as e:
            self.logger.error(f"Error checking cart icon visibility: {str(e)}")
            return False

    def get_add_to_cart_button_text_by_name(self, product_name):
        """
        Get the text of the add/remove button for a specific product.
        
        Args:
            product_name (str): Name of the product
            
        Returns:
            str: Button text ('Add to cart' or 'Remove')
        """
        try:
            # Wait for inventory items to be loaded
            self.wait.until(EC.visibility_of_all_elements_located(self.inventory_items))
            
            # Get all inventory items
            inventory_items = self.driver.find_elements(*self.inventory_items)
            
            for item in inventory_items:
                try:
                    # Find the product name within this item
                    name_element = item.find_element(By.CSS_SELECTOR, ".inventory_item_name")
                    if name_element.text == product_name:
                        # Find the button within this item
                        button = item.find_element(By.CSS_SELECTOR, "button")
                        button_text = button.text
                        
                        self.logger.info(f"Button text for '{product_name}': {button_text}")
                        return button_text
                        
                except Exception as e:
                    self.logger.debug(f"Error checking item: {str(e)}")
                    continue
            
            self.logger.error(f"Button not found for product: {product_name}")
            return ""
            
        except TimeoutException:
            self.logger.error("Inventory items not loaded")
            return ""
        except Exception as e:
            self.logger.error(f"Error getting button text: {str(e)}")
            return ""

    def is_cart_icon_clickable(self):
        """
        Check if the shopping cart icon is clickable.
        
        Returns:
            bool: True if cart icon is clickable, False otherwise
        """
        try:
            cart_icon = self.wait.until(EC.element_to_be_clickable(self.shopping_cart_link))
            is_clickable = cart_icon.is_enabled()
            self.logger.info(f"Cart icon clickable: {is_clickable}")
            return is_clickable
        except Exception as e:
            self.logger.error(f"Error checking cart icon clickability: {str(e)}")
            return False