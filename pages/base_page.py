# =============================================================================
# BASE PAGE CLASS - Foundation for all page objects
# =============================================================================
# This file contains the BasePage class which provides common functionality
# for all page objects in the test automation framework.
# It includes reusable methods for element interactions, waits, and validations.
# =============================================================================

__test__ = False  # Prevent pytest from collecting this class as a test

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import logging

class BasePage:
    """
    Base Page class that provides common functionality for all page objects.
    
    This class serves as the foundation for all page object classes in the framework.
    It contains reusable methods for element interactions, waits, and common operations
    that can be inherited by specific page classes.
    
    Attributes:
        driver: WebDriver instance for browser automation
        default_timeout: Default timeout value for explicit waits (10 seconds)
    """
    
    def __init__(self, driver):
        """
        Initialize the BasePage with WebDriver instance.
        
        Args:
            driver: WebDriver instance (Chrome, Firefox, etc.)
        """
        self.driver = driver
        self.default_timeout = 10
        
        # Set up logging for better debugging
        self.logger = logging.getLogger(__name__)

    def click(self, locator, timeout=10):
        """
        Click on an element after waiting for it to be clickable.
        
        This method waits for the element to be clickable before performing the click action.
        It uses explicit wait to ensure element is ready for interaction.
        
        Args:
            locator: Tuple containing (By.TYPE, "locator_value")
            timeout: Maximum time to wait for element (default: 10 seconds)
            
        Raises:
            TimeoutException: If element is not clickable within timeout period
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
            self.logger.info(f"Successfully clicked element: {locator}")
        except TimeoutException:
            self.logger.error(f"Element not clickable within {timeout} seconds: {locator}")
            raise

    def type_text(self, locator, text, timeout=10, clear_first=True):
        """
        Type text into an input field after waiting for it to be visible.
        
        This method waits for the element to be visible, optionally clears existing text,
        and then types the provided text.
        
        Args:
            locator: Tuple containing (By.TYPE, "locator_value")
            text: Text to type into the field
            timeout: Maximum time to wait for element (default: 10 seconds)
            clear_first: Whether to clear existing text before typing (default: True)
            
        Raises:
            TimeoutException: If element is not visible within timeout period
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            if clear_first:
                element.clear()
            element.send_keys(text)
            self.logger.info(f"Successfully typed text into element: {locator}")
        except TimeoutException:
            self.logger.error(f"Element not visible within {timeout} seconds: {locator}")
            raise

    def get_text(self, locator, timeout=10):
        """
        Get text content from an element after waiting for it to be visible.
        
        This method waits for the element to be visible and then returns its text content.
        
        Args:
            locator: Tuple containing (By.TYPE, "locator_value")
            timeout: Maximum time to wait for element (default: 10 seconds)
            
        Returns:
            str: Text content of the element
            
        Raises:
            TimeoutException: If element is not visible within timeout period
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            text = element.text
            self.logger.info(f"Successfully retrieved text from element: {locator}")
            return text
        except TimeoutException:
            self.logger.error(f"Element not visible within {timeout} seconds: {locator}")
            raise

    def is_element_visible(self, locator, timeout=10):
        """
        Check if an element is visible on the page.
        
        This method checks whether an element is visible without throwing an exception.
        It's useful for conditional logic in tests.
        
        Args:
            locator: Tuple containing (By.TYPE, "locator_value")
            timeout: Maximum time to wait for element (default: 10 seconds)
            
        Returns:
            bool: True if element is visible, False otherwise
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            self.logger.info(f"Element is visible: {locator}")
            return True
        except TimeoutException:
            self.logger.info(f"Element is not visible: {locator}")
            return False

    def is_element_present(self, locator, timeout=10):
        """
        Check if an element is present in the DOM (may not be visible).
        
        This method checks for element presence in the DOM structure,
        regardless of visibility state.
        
        Args:
            locator: Tuple containing (By.TYPE, "locator_value")
            timeout: Maximum time to wait for element (default: 10 seconds)
            
        Returns:
            bool: True if element is present, False otherwise
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            self.logger.info(f"Element is present: {locator}")
            return True
        except TimeoutException:
            self.logger.info(f"Element is not present: {locator}")
            return False

    def wait_for_page_load(self, timeout=30):
        """
        Wait for the page to fully load by checking document ready state.
        
        This method waits for the page's JavaScript to finish loading
        by checking the document.readyState property.
        
        Args:
            timeout: Maximum time to wait for page load (default: 30 seconds)
            
        Returns:
            bool: True if page loaded successfully, False otherwise
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda driver: driver.execute_script("return document.readyState") == "complete"
            )
            self.logger.info("Page loaded successfully")
            return True
        except TimeoutException:
            self.logger.error(f"Page did not load within {timeout} seconds")
            return False

    def get_current_url(self):
        """
        Get the current URL of the page.
        
        Returns:
            str: Current URL of the browser
        """
        current_url = self.driver.current_url
        self.logger.info(f"Current URL: {current_url}")
        return current_url

    def get_page_title(self):
        """
        Get the title of the current page.
        
        Returns:
            str: Title of the current page
        """
        title = self.driver.title
        self.logger.info(f"Page title: {title}")
        return title
