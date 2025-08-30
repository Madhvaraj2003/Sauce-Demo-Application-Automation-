# =============================================================================
# LOGIN PAGE CLASS - Page Object Model for SauceDemo Login Page
# =============================================================================
# This file contains the LoginPage class which handles all interactions
# with the SauceDemo login page (https://www.saucedemo.com/).
# It includes methods for login functionality, error handling, and validation.
# =============================================================================

__test__ = False  # Prevent pytest from collecting this class as a test

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from pages.base_page import BasePage
import logging

class LoginPage(BasePage):
    """
    Page Object Model class for SauceDemo Login Page.
    
    This class inherits from BasePage and provides specific functionality
    for interacting with the login page elements and performing login operations.
    It handles different user types and their expected behaviors.
    
    Supported User Types:
        - standard_user: Normal user with full access
        - performance_glitch_user: User with performance issues
        - locked_out_user: User that is locked out (should show error)
        - problem_user: User with UI issues
        - error_user: User with error scenarios
        - visual_user: User for visual testing
    """
    
    def __init__(self, driver):
        """
        Initialize the LoginPage with WebDriver instance.
        
        Args:
            driver: WebDriver instance for browser automation
        """
        super().__init__(driver)  # Initialize parent BasePage class
        self.wait = WebDriverWait(driver, 10)
        self.logger = logging.getLogger(__name__)

        # =============================================================================
        # PAGE ELEMENT LOCATORS
        # =============================================================================
        # All locators for elements on the login page
        # Using tuple format (By.TYPE, "locator_value") for consistency
        # =============================================================================
        
        # Input fields
        self.username_input = (By.ID, "user-name")
        self.password_input = (By.ID, "password")
        
        # Buttons
        self.login_button = (By.ID, "login-button")
        
        # Error and validation elements
        self.error_message = (By.CSS_SELECTOR, "h3[data-test='error']")
        self.error_close_button = (By.CSS_SELECTOR, "button.error-button")
        
        # Page identification elements
        self.login_logo = (By.CSS_SELECTOR, ".login_logo")
        self.login_container = (By.CSS_SELECTOR, ".login_container")
        
        # Credentials information (visible on page)
        self.accepted_usernames = (By.ID, "login_credentials")
        self.password_info = (By.CSS_SELECTOR, ".login_password")

    def navigate_to_login_page(self):
        """
        Navigate to the SauceDemo login page.
        
        This method navigates to the login page and waits for it to load completely.
        It also validates that we're on the correct page.
        
        Returns:
            bool: True if navigation successful, False otherwise
        """
        try:
            self.driver.get("https://www.saucedemo.com/")
            self.wait_for_page_load()
            
            # Verify we're on the login page by checking for login elements
            if self.is_element_visible(self.login_logo) and self.is_element_visible(self.username_input):
                self.logger.info("Successfully navigated to login page")
                return True
            else:
                self.logger.error("Failed to navigate to login page - elements not found")
                return False
                
        except Exception as e:
            self.logger.error(f"Error navigating to login page: {str(e)}")
            return False

    def enter_username(self, username):
        """
        Enter username into the username field.
        
        This method clears any existing text and enters the provided username.
        It includes validation to ensure the text was entered correctly.
        
        Args:
            username (str): Username to enter
            
        Returns:
            bool: True if username entered successfully, False otherwise
        """
        try:
            # Wait for username field to be visible and clear it
            username_element = self.wait.until(EC.visibility_of_element_located(self.username_input))
            username_element.clear()
            
            # Enter the username
            username_element.send_keys(username)
            
            # Verify the username was entered correctly
            entered_value = username_element.get_attribute("value")
            if entered_value == username:
                self.logger.info(f"Successfully entered username: {username}")
                return True
            else:
                self.logger.error(f"Username entry failed. Expected: {username}, Got: {entered_value}")
                return False
                
        except TimeoutException:
            self.logger.error("Username field not found or not visible")
            return False
        except Exception as e:
            self.logger.error(f"Error entering username: {str(e)}")
            return False

    def enter_password(self, password):
        """
        Enter password into the password field.
        
        This method clears any existing text and enters the provided password.
        For security reasons, it doesn't log the actual password value.
        
        Args:
            password (str): Password to enter
            
        Returns:
            bool: True if password entered successfully, False otherwise
        """
        try:
            # Wait for password field to be visible and clear it
            password_element = self.wait.until(EC.visibility_of_element_located(self.password_input))
            password_element.clear()
            
            # Enter the password
            password_element.send_keys(password)
            
            # Verify password was entered (check length for security)
            entered_value = password_element.get_attribute("value")
            if len(entered_value) == len(password):
                self.logger.info("Successfully entered password")
                return True
            else:
                self.logger.error("Password entry failed - length mismatch")
                return False
                
        except TimeoutException:
            self.logger.error("Password field not found or not visible")
            return False
        except Exception as e:
            self.logger.error(f"Error entering password: {str(e)}")
            return False

    def click_login_button(self):
        """
        Click the login button to submit the login form.
        
        This method waits for the login button to be clickable and then clicks it.
        It uses explicit waits to handle page transitions properly.
        
        Returns:
            bool: True if login button clicked successfully, False otherwise
        """
        try:
            # Wait for login button to be clickable and click it
            login_btn = self.wait.until(EC.element_to_be_clickable(self.login_button))
            login_btn.click()
            
            self.logger.info("Successfully clicked login button")
            
            # Wait for either page transition (URL change) or error message to appear
            # This replaces time.sleep with proper explicit wait
            try:
                # Wait for either successful redirect OR error message
                WebDriverWait(self.driver, 5).until(
                    lambda driver: "inventory.html" in driver.current_url or 
                                 self.is_element_visible(self.error_message, timeout=1)
                )
            except TimeoutException:
                # If neither happens, that's still okay - login attempt was made
                pass
            
            return True
            
        except TimeoutException:
            self.logger.error("Login button not found or not clickable")
            return False
        except Exception as e:
            self.logger.error(f"Error clicking login button: {str(e)}")
            return False

    def login(self, username, password):
        """
        Perform complete login action with username and password.
        
        This is the main login method that combines all login steps:
        1. Enter username
        2. Enter password  
        3. Click login button
        
        Args:
            username (str): Username for login
            password (str): Password for login
            
        Returns:
            bool: True if all login steps completed successfully, False otherwise
        """
        try:
            self.logger.info(f"Attempting login with username: {username}")
            
            # Step 1: Enter username
            if not self.enter_username(username):
                self.logger.error("Failed to enter username")
                return False
            
            # Step 2: Enter password
            if not self.enter_password(password):
                self.logger.error("Failed to enter password")
                return False
            
            # Step 3: Click login button
            if not self.click_login_button():
                self.logger.error("Failed to click login button")
                return False
            
            self.logger.info(f"Login process completed for user: {username}")
            return True
            
        except Exception as e:
            self.logger.error(f"Unexpected error during login: {str(e)}")
            return False

    def get_error_message(self):
        """
        Get the error message displayed on login failure.
        
        This method checks for error messages that appear when login fails.
        It handles cases where no error message is present.
        
        Returns:
            str: Error message text if present, None if no error message
        """
        try:
            # Wait for error message to appear (shorter timeout for error scenarios)
            error_element = self.wait.until(EC.visibility_of_element_located(self.error_message))
            error_text = error_element.text
            
            self.logger.info(f"Error message found: {error_text}")
            return error_text
            
        except TimeoutException:
            self.logger.info("No error message found")
            return None
        except Exception as e:
            self.logger.error(f"Error retrieving error message: {str(e)}")
            return None

    def is_error_message_displayed(self):
        """
        Check if an error message is currently displayed.
        
        This method is useful for validation in test cases to check
        if login failed as expected.
        
        Returns:
            bool: True if error message is displayed, False otherwise
        """
        return self.is_element_visible(self.error_message, timeout=5)

    def close_error_message(self):
        """
        Close the error message by clicking the X button.
        
        This method closes error messages that have a close button,
        useful for test cleanup or retrying login attempts.
        
        Returns:
            bool: True if error message closed successfully, False otherwise
        """
        try:
            if self.is_element_visible(self.error_close_button, timeout=2):
                self.click(self.error_close_button)
                self.logger.info("Successfully closed error message")
                return True
            else:
                self.logger.info("No error message close button found")
                return False
                
        except Exception as e:
            self.logger.error(f"Error closing error message: {str(e)}")
            return False

    def is_login_successful(self):
        """
        Check if login was successful by verifying URL change.
        
        This method checks if we've been redirected away from the login page,
        which indicates successful login.
        
        Returns:
            bool: True if login successful (URL contains inventory), False otherwise
        """
        try:
            current_url = self.get_current_url()
            
            # Successful login redirects to inventory page
            if "inventory.html" in current_url:
                self.logger.info("Login successful - redirected to inventory page")
                return True
            else:
                self.logger.info(f"Login not successful - still on URL: {current_url}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error checking login success: {str(e)}")
            return False

    def get_accepted_usernames(self):
        """
        Get the list of accepted usernames displayed on the login page.
        
        This method extracts the accepted usernames from the login page
        for reference in test data or validation.
        
        Returns:
            list: List of accepted usernames, empty list if not found
        """
        try:
            if self.is_element_visible(self.accepted_usernames, timeout=5):
                usernames_text = self.get_text(self.accepted_usernames)
                # Parse the usernames from the text
                usernames = []
                lines = usernames_text.split('\n')
                for line in lines:
                    if line.strip() and not line.startswith('Accepted'):
                        usernames.append(line.strip())
                
                self.logger.info(f"Found accepted usernames: {usernames}")
                return usernames
            else:
                self.logger.warning("Accepted usernames section not found")
                return []
                
        except Exception as e:
            self.logger.error(f"Error getting accepted usernames: {str(e)}")
            return []

    def get_password_info(self):
        """
        Get the password information displayed on the login page.
        
        Returns:
            str: Password information text, None if not found
        """
        try:
            if self.is_element_visible(self.password_info, timeout=5):
                password_text = self.get_text(self.password_info)
                self.logger.info(f"Found password info: {password_text}")
                return password_text
            else:
                self.logger.warning("Password info section not found")
                return None
                
        except Exception as e:
            self.logger.error(f"Error getting password info: {str(e)}")
            return None

    def validate_login_page_elements(self):
        """
        Validate that all expected elements are present on the login page.
        
        This method performs a comprehensive check of all login page elements
        to ensure the page loaded correctly.
        
        Returns:
            dict: Dictionary with element names as keys and boolean values indicating presence
        """
        elements_status = {}
        
        # List of elements to check
        elements_to_check = {
            'username_input': self.username_input,
            'password_input': self.password_input,
            'login_button': self.login_button,
            'login_logo': self.login_logo,
            'login_container': self.login_container
        }
        
        # Check each element
        for element_name, locator in elements_to_check.items():
            elements_status[element_name] = self.is_element_visible(locator, timeout=5)
            
        self.logger.info(f"Login page elements validation: {elements_status}")
        return elements_status
