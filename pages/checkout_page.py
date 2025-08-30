"""
Checkout Page Object Model

This module contains the CheckoutPage class which handles all checkout-related
functionality including:
- Checkout information form
- Order summary validation
- Order completion
- Confirmation page validation

Author: Test Automation Framework
Date: 2024
"""

import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from pages.base_page import BasePage

# Configure logging
logger = logging.getLogger(__name__)

class CheckoutPage(BasePage):
    """
    Page Object Model for Checkout functionality.
    
    This class handles all checkout-related operations including:
    - Filling checkout information
    - Validating order summary
    - Completing the order
    - Verifying confirmation
    """
    
    def __init__(self, driver):
        """Initialize CheckoutPage with WebDriver instance."""
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 10)
        logger.info("CheckoutPage initialized")
    
    # =============================================================================
    # CHECKOUT INFORMATION PAGE LOCATORS
    # =============================================================================
    
    # Checkout information form
    CHECKOUT_INFO_CONTAINER = (By.ID, "checkout_info_container")
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    
    # Error handling
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    ERROR_BUTTON = (By.CLASS_NAME, "error-button")
    
    # =============================================================================
    # CHECKOUT OVERVIEW PAGE LOCATORS
    # =============================================================================
    
    # Overview page container
    CHECKOUT_SUMMARY_CONTAINER = (By.ID, "checkout_summary_container")
    SUMMARY_INFO = (By.CLASS_NAME, "summary_info")
    
    # Cart items in summary
    CART_LIST = (By.CLASS_NAME, "cart_list")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEM_DESC = (By.CLASS_NAME, "inventory_item_desc")
    CART_ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    CART_QUANTITY = (By.CLASS_NAME, "cart_quantity")
    
    # Payment information
    PAYMENT_INFO = (By.CLASS_NAME, "summary_info")
    SUMMARY_SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    SUMMARY_TAX = (By.CLASS_NAME, "summary_tax_label")
    SUMMARY_TOTAL = (By.CLASS_NAME, "summary_total_label")
    
    # Action buttons
    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON_OVERVIEW = (By.ID, "cancel")
    
    # =============================================================================
    # CHECKOUT COMPLETE PAGE LOCATORS
    # =============================================================================
    
    # Complete page container
    CHECKOUT_COMPLETE_CONTAINER = (By.ID, "checkout_complete_container")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT = (By.CLASS_NAME, "complete-text")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")
    
    # =============================================================================
    # CHECKOUT INFORMATION METHODS
    # =============================================================================
    
    def is_on_checkout_info_page(self):
        """
        Verify if currently on checkout information page.
        
        Returns:
            bool: True if on checkout info page, False otherwise
        """
        try:
            current_url = self.driver.current_url
            is_checkout_page = "checkout-step-one.html" in current_url
            
            if is_checkout_page:
                # Verify checkout info container is present
                self.wait.until(EC.presence_of_element_located(self.CHECKOUT_INFO_CONTAINER))
                logger.info("Checkout information page verification: True")
                return True
            else:
                logger.info(f"Not on checkout info page. Current URL: {current_url}")
                return False
        except TimeoutException:
            logger.error("Checkout information page verification failed")
            return False
    
    def fill_checkout_information(self, first_name, last_name, postal_code):
        """
        Fill in the checkout information form.
        
        Args:
            first_name (str): First name to enter
            last_name (str): Last name to enter
            postal_code (str): Postal code to enter
            
        Returns:
            bool: True if information filled successfully, False otherwise
        """
        try:
            logger.info("Filling checkout information form")
            
            # Verify we're on checkout info page
            if not self.is_on_checkout_info_page():
                logger.error("Not on checkout information page")
                return False
            
            # Fill first name
            first_name_field = self.wait.until(
                EC.element_to_be_clickable(self.FIRST_NAME_INPUT)
            )
            first_name_field.clear()
            first_name_field.send_keys(first_name)
            logger.info(f"Entered first name: {first_name}")
            
            # Fill last name
            last_name_field = self.wait.until(
                EC.element_to_be_clickable(self.LAST_NAME_INPUT)
            )
            last_name_field.clear()
            last_name_field.send_keys(last_name)
            logger.info(f"Entered last name: {last_name}")
            
            # Fill postal code
            postal_code_field = self.wait.until(
                EC.element_to_be_clickable(self.POSTAL_CODE_INPUT)
            )
            postal_code_field.clear()
            postal_code_field.send_keys(postal_code)
            logger.info(f"Entered postal code: {postal_code}")
            
            # Verify all fields are filled
            assert first_name_field.get_attribute("value") == first_name
            assert last_name_field.get_attribute("value") == last_name
            assert postal_code_field.get_attribute("value") == postal_code
            
            logger.info("Successfully filled all checkout information fields")
            return True
            
        except Exception as e:
            logger.error(f"Failed to fill checkout information: {str(e)}")
            return False
    
    def continue_to_summary(self):
        """
        Click continue button to proceed to order summary.
        
        Returns:
            bool: True if successfully continued to summary, False otherwise
        """
        try:
            logger.info("Clicking continue button to proceed to summary")
            
            # Click continue button
            continue_button = self.wait.until(
                EC.element_to_be_clickable(self.CONTINUE_BUTTON)
            )
            continue_button.click()
            
            # Wait for navigation to overview page
            self.wait.until(lambda driver: "checkout-step-two.html" in driver.current_url)
            
            # Verify we're on checkout overview page
            self.wait.until(EC.presence_of_element_located(self.CHECKOUT_SUMMARY_CONTAINER))
            
            logger.info("Successfully continued to checkout overview page")
            return True
            
        except Exception as e:
            logger.error(f"Failed to continue to summary: {str(e)}")
            return False
    
    # =============================================================================
    # CHECKOUT OVERVIEW METHODS
    # =============================================================================
    
    def is_on_checkout_overview(self):
        """
        Verify if currently on checkout overview page.
        
        Returns:
            bool: True if on checkout overview page, False otherwise
        """
        try:
            current_url = self.driver.current_url
            is_overview_page = "checkout-step-two.html" in current_url
            
            if is_overview_page:
                # Verify checkout summary container is present
                self.wait.until(EC.presence_of_element_located(self.CHECKOUT_SUMMARY_CONTAINER))
                logger.info("Checkout overview page verification: True")
                return True
            else:
                logger.info(f"Not on checkout overview page. Current URL: {current_url}")
                return False
        except TimeoutException:
            logger.error("Checkout overview page verification failed")
            return False
    
    def get_order_summary(self):
        """
        Get comprehensive order summary information.
        
        Returns:
            dict: Order summary containing items and payment info, or None if failed
        """
        try:
            logger.info("Retrieving order summary information")
            
            # Verify we're on checkout overview page
            if not self.is_on_checkout_overview():
                logger.error("Not on checkout overview page")
                return None
            
            # Get cart items from summary
            cart_items = self.driver.find_elements(*self.CART_ITEMS)
            items_data = []
            
            for index, item in enumerate(cart_items, 1):
                try:
                    name_element = item.find_element(*self.CART_ITEM_NAME)
                    price_element = item.find_element(*self.CART_ITEM_PRICE)
                    desc_element = item.find_element(*self.CART_ITEM_DESC)
                    quantity_element = item.find_element(*self.CART_QUANTITY)
                    
                    item_data = {
                        "index": index,
                        "name": name_element.text,
                        "description": desc_element.text,
                        "price": price_element.text,
                        "quantity": quantity_element.text
                    }
                    items_data.append(item_data)
                    logger.info(f"Summary Item {index}: {item_data['name']} - {item_data['price']}")
                    
                except Exception as e:
                    logger.error(f"Failed to extract data for item {index}: {str(e)}")
                    continue
            
            # Get payment information
            payment_info = {}
            
            try:
                subtotal_element = self.driver.find_element(*self.SUMMARY_SUBTOTAL)
                payment_info["subtotal"] = subtotal_element.text
                logger.info(f"Subtotal: {payment_info['subtotal']}")
            except:
                logger.warning("Subtotal not found")
            
            try:
                tax_element = self.driver.find_element(*self.SUMMARY_TAX)
                payment_info["tax"] = tax_element.text
                logger.info(f"Tax: {payment_info['tax']}")
            except:
                logger.warning("Tax not found")
            
            try:
                total_element = self.driver.find_element(*self.SUMMARY_TOTAL)
                payment_info["total"] = total_element.text
                logger.info(f"Total: {payment_info['total']}")
            except:
                logger.warning("Total not found")
            
            order_summary = {
                "items": items_data,
                "payment_info": payment_info
            }
            
            logger.info(f"Successfully retrieved order summary with {len(items_data)} items")
            return order_summary
            
        except Exception as e:
            logger.error(f"Failed to get order summary: {str(e)}")
            return None
    
    def finish_order(self):
        """
        Click finish button to complete the order.
        
        Returns:
            bool: True if order finished successfully, False otherwise
        """
        try:
            logger.info("Clicking finish button to complete order")
            
            # Verify we're on checkout overview page
            if not self.is_on_checkout_overview():
                logger.error("Not on checkout overview page")
                return False
            
            # Click finish button
            finish_button = self.wait.until(
                EC.element_to_be_clickable(self.FINISH_BUTTON)
            )
            finish_button.click()
            
            # Wait for navigation to complete page
            self.wait.until(lambda driver: "checkout-complete.html" in driver.current_url)
            
            # Verify we're on checkout complete page
            self.wait.until(EC.presence_of_element_located(self.CHECKOUT_COMPLETE_CONTAINER))
            
            logger.info("Successfully completed the order")
            return True
            
        except Exception as e:
            logger.error(f"Failed to finish order: {str(e)}")
            return False
    
    # =============================================================================
    # CHECKOUT COMPLETE METHODS
    # =============================================================================
    
    def is_on_checkout_complete(self):
        """
        Verify if currently on checkout complete page.
        
        Returns:
            bool: True if on checkout complete page, False otherwise
        """
        try:
            current_url = self.driver.current_url
            is_complete_page = "checkout-complete.html" in current_url
            
            if is_complete_page:
                # Verify checkout complete container is present
                self.wait.until(EC.presence_of_element_located(self.CHECKOUT_COMPLETE_CONTAINER))
                logger.info("Checkout complete page verification: True")
                return True
            else:
                logger.info(f"Not on checkout complete page. Current URL: {current_url}")
                return False
        except TimeoutException:
            logger.error("Checkout complete page verification failed")
            return False
    
    def get_confirmation_details(self):
        """
        Get order confirmation details from complete page.
        
        Returns:
            dict: Confirmation details containing header and message, or None if failed
        """
        try:
            logger.info("Retrieving order confirmation details")
            
            # Verify we're on checkout complete page
            if not self.is_on_checkout_complete():
                logger.error("Not on checkout complete page")
                return None
            
            confirmation_details = {}
            
            # Get confirmation header
            try:
                header_element = self.wait.until(
                    EC.presence_of_element_located(self.COMPLETE_HEADER)
                )
                confirmation_details["header"] = header_element.text
                logger.info(f"Confirmation header: {confirmation_details['header']}")
            except:
                logger.warning("Confirmation header not found")
                confirmation_details["header"] = None
            
            # Get confirmation message
            try:
                message_element = self.wait.until(
                    EC.presence_of_element_located(self.COMPLETE_TEXT)
                )
                confirmation_details["message"] = message_element.text
                logger.info(f"Confirmation message: {confirmation_details['message']}")
            except:
                logger.warning("Confirmation message not found")
                confirmation_details["message"] = None
            
            logger.info("Successfully retrieved confirmation details")
            return confirmation_details
            
        except Exception as e:
            logger.error(f"Failed to get confirmation details: {str(e)}")
            return None
    
    def back_to_products(self):
        """
        Click back to products button to return to inventory.
        
        Returns:
            bool: True if successfully returned to products, False otherwise
        """
        try:
            logger.info("Clicking back to products button")
            
            # Verify we're on checkout complete page
            if not self.is_on_checkout_complete():
                logger.error("Not on checkout complete page")
                return False
            
            # Click back to products button
            back_button = self.wait.until(
                EC.element_to_be_clickable(self.BACK_HOME_BUTTON)
            )
            back_button.click()
            
            # Wait for navigation to inventory page
            self.wait.until(lambda driver: "inventory.html" in driver.current_url)
            
            logger.info("Successfully returned to products page")
            return True
            
        except Exception as e:
            logger.error(f"Failed to return to products: {str(e)}")
            return False
    
    # =============================================================================
    # ERROR HANDLING METHODS
    # =============================================================================
    
    def get_error_message(self):
        """
        Get error message if present on checkout pages.
        
        Returns:
            str: Error message text, or None if no error
        """
        try:
            error_element = self.driver.find_element(*self.ERROR_MESSAGE)
            error_text = error_element.text
            logger.info(f"Error message found: {error_text}")
            return error_text
        except NoSuchElementException:
            return None
    
    def clear_error_message(self):
        """
        Clear error message by clicking error button.
        
        Returns:
            bool: True if error cleared successfully, False otherwise
        """
        try:
            error_button = self.driver.find_element(*self.ERROR_BUTTON)
            error_button.click()
            logger.info("Error message cleared")
            return True
        except NoSuchElementException:
            logger.info("No error message to clear")
            return True
        except Exception as e:
            logger.error(f"Failed to clear error message: {str(e)}")
            return False