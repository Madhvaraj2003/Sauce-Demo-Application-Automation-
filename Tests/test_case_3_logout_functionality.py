# =============================================================================
# TEST CASE 3: VALIDATE LOGOUT FUNCTIONALITY - SauceDemo Authentication Testing
# =============================================================================
# This file contains test case for validating logout functionality
# of the SauceDemo e-commerce application (https://www.saucedemo.com/).
# 
# Test Coverage:
# - Login with valid credentials
# - Logout button visibility and functionality
# - Proper redirection to login screen after logout
# =============================================================================

import pytest
import logging
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

# Configure logging for test execution
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# =============================================================================
# TEST CASE 3: VALIDATE LOGOUT FUNCTIONALITY
# =============================================================================

def test_logout_functionality(driver):
    """
    Test Case 3: Validate logout functionality.
    
    This test validates that:
    1. User can login with valid credentials
    2. Logout button is visible after login
    3. Clicking logout properly logs the user out
    4. User is redirected to the login screen upon logout
    
    Test Steps:
    1. Login with valid credentials (standard_user)
    2. Verify successful login to inventory page
    3. Verify logout button is visible and accessible
    4. Click logout button
    5. Verify redirection to login screen
    
    Expected Result:
    - User should be redirected to the login screen upon logout
    """
    
    logger.info("Starting Test Case 3: Logout functionality validation")
    
    # Initialize page objects using proper POM
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    
    # =============================================================================
    # STEP 1: LOGIN WITH VALID CREDENTIALS
    # =============================================================================
    logger.info("Step 1: Logging in with valid credentials")
    
    # Login with standard user
    login_success = login_page.login("standard_user", "secret_sauce")
    assert login_success, "Login failed with valid credentials"
    
    # Verify successful login and redirection to inventory page
    assert login_page.is_login_successful(), "Login validation failed"
    current_url = driver.current_url
    assert "inventory.html" in current_url, f"Expected inventory page, got: {current_url}"
    logger.info("✓ Successfully logged in to inventory page")
    
    # =============================================================================
    # STEP 2: VERIFY LOGOUT BUTTON IS VISIBLE
    # =============================================================================
    logger.info("Step 2: Verifying logout button visibility")
    
    # Open the menu to access logout option
    menu_opened = inventory_page.open_menu()
    assert menu_opened, "Failed to open navigation menu"
    logger.info("✓ Navigation menu opened successfully")
    
    # Verify logout option is visible using explicit wait
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    
    logout_link_locator = (By.ID, "logout_sidebar_link")
    logout_element = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(logout_link_locator)
    )
    assert logout_element.is_displayed(), "Logout button is not visible"
    assert logout_element.is_enabled(), "Logout button is not clickable"
    logger.info("✓ Logout button is visible and accessible")
    
    # =============================================================================
    # STEP 3: PERFORM LOGOUT
    # =============================================================================
    logger.info("Step 3: Performing logout")
    
    # Click logout button
    logout_success = inventory_page.logout()
    assert logout_success, "Logout action failed"
    logger.info("✓ Logout action completed successfully")
    
    # =============================================================================
    # STEP 4: VERIFY REDIRECTION TO LOGIN SCREEN
    # =============================================================================
    logger.info("Step 4: Verifying redirection to login screen")
    
    # Verify redirection to login page
    WebDriverWait(driver, 10).until(
        lambda driver: driver.current_url == "https://www.saucedemo.com/"
    )
    
    final_url = driver.current_url
    assert final_url == "https://www.saucedemo.com/", (
        f"Expected login page (https://www.saucedemo.com/), but got: {final_url}"
    )
    logger.info(f"✓ Successfully redirected to login screen: {final_url}")
    
    # Verify login page elements are visible
    assert login_page.is_element_visible(login_page.username_input, timeout=10), (
        "Username field not visible on login page"
    )
    assert login_page.is_element_visible(login_page.password_input, timeout=10), (
        "Password field not visible on login page"
    )
    assert login_page.is_element_visible(login_page.login_button, timeout=10), (
        "Login button not visible on login page"
    )
    logger.info("✓ All login page elements are visible after logout")
    
    # =============================================================================
    # TEST COMPLETION
    # =============================================================================
    logger.info("✓ Test Case 3: Logout functionality validation completed successfully")
    logger.info("✓ User was successfully redirected to login screen upon logout")