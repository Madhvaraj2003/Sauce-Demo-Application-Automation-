# =============================================================================
# PYTEST CONFIGURATION FILE - Test Setup and Fixtures
# =============================================================================
# This file contains pytest fixtures and configuration for the SauceDemo
# test automation framework. It provides shared setup and teardown functionality
# for all test cases in the project.
#
# Key Features:
# - WebDriver setup and configuration
# - Browser options and capabilities
# - Test environment initialization
# - Automatic cleanup after tests
# =============================================================================

import pytest
import logging
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
import os
import time

# Configure logging for the test framework
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# =============================================================================
# BROWSER CONFIGURATION CONSTANTS
# =============================================================================
# Define constants for browser configuration to make them easily configurable
# =============================================================================

# Default browser settings
DEFAULT_BROWSER = "chrome"
DEFAULT_TIMEOUT = 10
DEFAULT_WINDOW_SIZE = "1920,1080"

# SauceDemo application URL
SAUCEDEMO_URL = "https://www.saucedemo.com/"

# =============================================================================
# WEBDRIVER FIXTURE - Main fixture for browser automation
# =============================================================================
# This fixture provides a configured WebDriver instance for all test cases.
# It handles browser setup, configuration, navigation, and cleanup.
# =============================================================================

@pytest.fixture(scope="function")
def driver():
    """
    WebDriver fixture that provides a configured browser instance for tests.
    
    This fixture:
    1. Sets up Chrome browser with optimal configuration
    2. Navigates to the SauceDemo login page
    3. Provides the driver instance to test functions
    4. Automatically cleans up after each test
    
    Scope: function - Creates a new browser instance for each test function
    This ensures test isolation and prevents test interference.
    
    Yields:
        WebDriver: Configured Chrome WebDriver instance
        
    Browser Configuration:
        - Incognito mode for clean state
        - Maximized window for better element visibility
        - Disabled notifications and popups
        - Optimized for test automation
    """
    
    logger.info("Setting up WebDriver for test execution")
    
    # =============================================================================
    # CHROME OPTIONS CONFIGURATION
    # =============================================================================
    # Configure Chrome browser options for optimal test execution
    # =============================================================================
    
    chrome_options = Options()
    
    # Privacy and security options
    chrome_options.add_argument("--incognito")  # Open in incognito mode for clean state
    chrome_options.add_argument("--no-sandbox")  # Bypass OS security model (for CI/CD)
    chrome_options.add_argument("--disable-dev-shm-usage")  # Overcome limited resource problems
    
    # Window and display options
    chrome_options.add_argument("--start-maximized")  # Start with maximized window
    chrome_options.add_argument(f"--window-size={DEFAULT_WINDOW_SIZE}")  # Set specific window size
    
    # Performance and stability options
    chrome_options.add_argument("--disable-extensions")  # Disable browser extensions
    chrome_options.add_argument("--disable-plugins")  # Disable plugins
    # chrome_options.add_argument("--disable-images")  # Disable image loading for faster execution (commented out for SauceDemo)
    # chrome_options.add_argument("--disable-javascript")  # Keep JavaScript enabled for SauceDemo functionality
    
    # Notification and popup options
    chrome_options.add_argument("--disable-notifications")  # Disable browser notifications
    chrome_options.add_argument("--disable-popup-blocking")  # Disable popup blocking
    
    # Automation-specific options
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")  # Hide automation indicators
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])  # Remove automation flag
    chrome_options.add_experimental_option('useAutomationExtension', False)  # Disable automation extension
    
    # Set user agent to avoid detection
    chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
    
    # =============================================================================
    # WEBDRIVER INITIALIZATION
    # =============================================================================
    # Initialize the Chrome WebDriver with configured options
    # =============================================================================
    
    try:
        # Initialize WebDriver with Chrome options
        driver = webdriver.Chrome(options=chrome_options)
        logger.info("Chrome WebDriver initialized successfully")
        
        # Set implicit wait for element finding
        driver.implicitly_wait(DEFAULT_TIMEOUT)
        
        # Set page load timeout
        driver.set_page_load_timeout(30)
        
        # Set script timeout for JavaScript execution
        driver.set_script_timeout(30)
        
        # Maximize window (additional safety measure)
        driver.maximize_window()
        logger.info("Browser window maximized")
        
        # =============================================================================
        # NAVIGATE TO APPLICATION
        # =============================================================================
        # Navigate to the SauceDemo application login page
        # =============================================================================
        
        logger.info(f"Navigating to SauceDemo application: {SAUCEDEMO_URL}")
        driver.get(SAUCEDEMO_URL)
        
        # Wait for page to load completely
        time.sleep(2)
        
        # Verify successful navigation
        current_url = driver.current_url
        if SAUCEDEMO_URL in current_url:
            logger.info("Successfully navigated to SauceDemo login page")
        else:
            logger.warning(f"Navigation may have failed. Current URL: {current_url}")
        
        # =============================================================================
        # YIELD DRIVER TO TEST
        # =============================================================================
        # Provide the configured driver to the test function
        # =============================================================================
        
        yield driver
        
    except Exception as e:
        logger.error(f"Error during WebDriver setup: {str(e)}")
        raise
        
    finally:
        # =============================================================================
        # CLEANUP AND TEARDOWN
        # =============================================================================
        # Ensure proper cleanup of WebDriver resources
        # =============================================================================
        
        try:
            if 'driver' in locals():
                logger.info("Cleaning up WebDriver resources")
                
                # Take screenshot on test failure (optional)
                # This can be uncommented if screenshot capture is needed
                # if hasattr(driver, 'save_screenshot'):
                #     timestamp = time.strftime("%Y%m%d_%H%M%S")
                #     screenshot_path = f"screenshots/cleanup_{timestamp}.png"
                #     driver.save_screenshot(screenshot_path)
                #     logger.info(f"Cleanup screenshot saved: {screenshot_path}")
                
                # Close all browser windows and quit driver
                driver.quit()
                logger.info("WebDriver cleanup completed successfully")
                
        except Exception as e:
            logger.error(f"Error during WebDriver cleanup: {str(e)}")

# =============================================================================
# ADDITIONAL FIXTURES (Can be uncommented and used as needed)
# =============================================================================

# @pytest.fixture(scope="session")
# def test_config():
#     """
#     Session-scoped fixture for test configuration data.
#     
#     This fixture provides configuration data that remains constant
#     throughout the entire test session.
#     
#     Returns:
#         dict: Configuration dictionary with test settings
#     """
#     return {
#         "base_url": SAUCEDEMO_URL,
#         "timeout": DEFAULT_TIMEOUT,
#         "browser": DEFAULT_BROWSER,
#         "window_size": DEFAULT_WINDOW_SIZE
#     }

# @pytest.fixture(scope="function")
# def login_page(driver):
#     """
#     Fixture that provides a LoginPage instance for tests.
#     
#     This fixture creates a LoginPage object with the WebDriver,
#     making it easy to use in tests without manual instantiation.
#     
#     Args:
#         driver: WebDriver fixture
#         
#     Returns:
#         LoginPage: Configured LoginPage instance
#     """
#     from pages.login_page import LoginPage
#     return LoginPage(driver)

# =============================================================================
# PYTEST HOOKS (Can be uncommented for additional functionality)
# =============================================================================

# def pytest_configure(config):
#     """
#     Called after command line options have been parsed.
#     
#     This hook can be used to configure pytest behavior,
#     set up logging, or initialize test environment.
#     """
#     logger.info("Pytest configuration started")

# def pytest_runtest_setup(item):
#     """
#     Called before each test item is executed.
#     
#     This hook can be used for test-specific setup
#     that needs to happen before each test.
#     """
#     logger.info(f"Setting up test: {item.name}")

# def pytest_runtest_teardown(item, nextitem):
#     """
#     Called after each test item is executed.
#     
#     This hook can be used for test-specific cleanup
#     that needs to happen after each test.
#     """
#     logger.info(f"Tearing down test: {item.name}")

# @pytest.fixture(autouse=True)
# def test_logging(request):
#     """
#     Auto-use fixture for test logging.
#     
#     This fixture automatically logs test start and end information
#     for better test execution tracking.
#     """
#     test_name = request.node.name
#     logger.info(f"Starting test: {test_name}")
#     
#     yield
#     
#     logger.info(f"Completed test: {test_name}")
