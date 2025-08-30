# =============================================================================
# LOGIN TEST CASES - Test Suite for SauceDemo Login Functionality
# =============================================================================
# This file contains comprehensive test cases for testing login functionality
# of the SauceDemo e-commerce application (https://www.saucedemo.com/).
# 
# Test Coverage:
# - Test Case 1: Login with various predefined users
# - Positive scenarios: Valid users with successful login
# - Negative scenarios: Locked out users with error validation
# - Edge cases: Different user types and their behaviors
# =============================================================================

import pytest
import logging
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

# Configure logging for test execution
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# =============================================================================
# TEST DATA CONFIGURATION
# =============================================================================
# Define test data for different user types and their expected behaviors
# Each tuple contains: (username, password, expected_url_fragment, expected_error_message)
# =============================================================================

LOGIN_TEST_DATA = [
    # =============================================================================
    # POSITIVE TEST CASES - Users that should successfully log in
    # =============================================================================
    
    # Standard User - Normal user with full access to all features
    ("standard_user", "secret_sauce", "inventory.html", None),
    
    # Performance Glitch User - User that experiences performance issues
    # This user should still be able to log in but may have slower response times
    ("performance_glitch_user", "secret_sauce", "inventory.html", None),
    
    # Problem User - User that encounters UI issues but can still log in
    ("problem_user", "secret_sauce", "inventory.html", None),
    
    # =============================================================================
    # NEGATIVE TEST CASES - Users that should NOT be able to log in
    # =============================================================================
    
    # Locked Out User - User account is locked and should show error message
    ("locked_out_user", "secret_sauce", None, "Epic sadface: Sorry, this user has been locked out."),
]

# Additional user types that might be available (uncomment if needed)
ADDITIONAL_TEST_DATA = [
    # Error User - User that encounters various error scenarios
    # ("error_user", "secret_sauce", "inventory.html", None),
    
    # Visual User - User for visual regression testing
    # ("visual_user", "secret_sauce", "inventory.html", None),
]

# =============================================================================
# TEST CASE 1: LOGIN WITH VARIOUS PREDEFINED USERS
# =============================================================================
# This test case validates login functionality with different user types
# It covers both positive and negative scenarios to ensure proper authentication
# =============================================================================

@pytest.mark.parametrize(
    "username,password,expected_url,expected_error",
    LOGIN_TEST_DATA,
    ids=[
        "standard_user_login",
        "performance_glitch_user_login", 
        "problem_user_login",
        "locked_out_user_error"
    ]
)
def test_login_with_predefined_users(driver, username, password, expected_url, expected_error):
    """
    Test login functionality with various predefined users from SauceDemo.
    
    This test validates that different user types behave as expected:
    - Valid users should successfully log in and be redirected to inventory page
    - Invalid/locked users should see appropriate error messages
    - Each user's access level and system response should behave as expected
    
    Test Steps:
    1. Navigate to login page (handled by conftest.py fixture)
    2. Enter username and password
    3. Click login button
    4. Validate the result based on user type:
       - For valid users: Check successful redirect to inventory page
       - For invalid users: Verify appropriate error message is displayed
    
    Args:
        driver: WebDriver fixture from conftest.py
        username (str): Username to test (from test data)
        password (str): Password to test (from test data)  
        expected_url (str): Expected URL fragment after login (None for failed logins)
        expected_error (str): Expected error message (None for successful logins)
    
    Expected Results:
        - Valid users (standard_user, performance_glitch_user, problem_user):
          Should be redirected to inventory.html page
        - Invalid users (locked_out_user):
          Should remain on login page with error message displayed
    """
    
    # =============================================================================
    # TEST SETUP AND INITIALIZATION
    # =============================================================================
    logger.info(f"Starting login test for user: {username}")
    
    # Initialize the LoginPage object
    login_page = LoginPage(driver)
    
    # Validate that we're starting from the login page
    assert "saucedemo.com" in driver.current_url, "Test should start from SauceDemo login page"
    
    # =============================================================================
    # TEST EXECUTION - PERFORM LOGIN ACTION
    # =============================================================================
    logger.info(f"Attempting login with username: {username}")
    
    # Step 1: Perform login action with provided credentials
    # This method handles entering username, password, and clicking login button
    login_success = login_page.login(username, password)
    
    # Verify that the login action was performed successfully (UI interaction)
    assert login_success, f"Login action failed for user: {username}"
    
    # =============================================================================
    # TEST VALIDATION - VERIFY EXPECTED BEHAVIOR
    # =============================================================================
    
    if expected_error:
        # =============================================================================
        # NEGATIVE SCENARIO VALIDATION - User should NOT be able to log in
        # =============================================================================
        logger.info(f"Validating error scenario for user: {username}")
        
        # Step 2a: Verify that error message is displayed
        assert login_page.is_error_message_displayed(), f"Error message should be displayed for user: {username}"
        
        # Step 2b: Get the actual error message text
        actual_error = login_page.get_error_message()
        assert actual_error is not None, f"Error message should not be None for user: {username}"
        
        # Step 2c: Verify the error message contains expected text
        assert expected_error in actual_error, (
            f"Expected error message to contain '{expected_error}', "
            f"but got '{actual_error}' for user: {username}"
        )
        
        # Step 2d: Verify user is still on login page (not redirected)
        current_url = driver.current_url
        assert "inventory.html" not in current_url, (
            f"User {username} should not be redirected to inventory page. "
            f"Current URL: {current_url}"
        )
        
        logger.info(f"✓ Error validation successful for user: {username}")
        
    else:
        # =============================================================================
        # POSITIVE SCENARIO VALIDATION - User should successfully log in
        # =============================================================================
        logger.info(f"Validating successful login for user: {username}")
        
        # Step 2a: Verify no error message is displayed
        assert not login_page.is_error_message_displayed(), (
            f"No error message should be displayed for valid user: {username}"
        )
        
        # Step 2b: Verify successful redirect to expected page
        current_url = driver.current_url
        assert expected_url in current_url, (
            f"Login failed for user {username}. "
            f"Expected URL to contain '{expected_url}', but got '{current_url}'"
        )
        
        # Step 2c: Additional validation for successful login using InventoryPage POM
        # Initialize InventoryPage to validate successful login
        inventory_page = InventoryPage(driver)
        
        # Verify that inventory page is properly loaded
        assert inventory_page.is_inventory_page_loaded(), (
            f"Inventory page not properly loaded for user: {username}"
        )
        
        # Verify that we can access inventory page elements
        validation_results = inventory_page.validate_inventory_page_elements()
        assert validation_results['page_title'], f"Page title not found for user: {username}"
        assert validation_results['inventory_container'], f"Inventory container not found for user: {username}"
        assert validation_results['products_present'], f"No products found for user: {username}"
        
        # Verify login success using LoginPage method as well
        assert login_page.is_login_successful(), (
            f"Login success validation failed for user: {username}"
        )
        
        logger.info(f"✓ Successful login and inventory page validation completed for user: {username}")
    
    # =============================================================================
    # TEST CLEANUP AND LOGGING
    # =============================================================================
    logger.info(f"Login test completed successfully for user: {username}")

# =============================================================================
# ADDITIONAL TEST CASES (Can be uncommented and extended as needed)
# =============================================================================

# @pytest.mark.parametrize("username,password", [
#     ("", "secret_sauce"),  # Empty username
#     ("standard_user", ""),  # Empty password  
#     ("", ""),  # Both empty
#     ("invalid_user", "secret_sauce"),  # Invalid username
#     ("standard_user", "wrong_password"),  # Wrong password
# ])
# def test_login_with_invalid_credentials(driver, username, password):
#     """
#     Test login with invalid credentials to ensure proper error handling.
#     
#     This test validates that the system properly handles invalid login attempts
#     and displays appropriate error messages.
#     """
#     login_page = LoginPage(driver)
#     
#     # Attempt login with invalid credentials
#     login_page.login(username, password)
#     
#     # Verify error message is displayed
#     assert login_page.is_error_message_displayed(), "Error message should be displayed for invalid credentials"
#     
#     # Verify user is not redirected
#     assert not login_page.is_login_successful(), "Login should not be successful with invalid credentials"

# def test_login_page_elements_visibility(driver):
#     """
#     Test that all required elements are visible on the login page.
#     
#     This test validates the login page UI elements to ensure
#     the page loads correctly and all necessary components are present.
#     """
#     login_page = LoginPage(driver)
#     
#     # Validate all login page elements
#     elements_status = login_page.validate_login_page_elements()
#     
#     # Assert all critical elements are present
#     critical_elements = ['username_input', 'password_input', 'login_button']
#     for element in critical_elements:
#         assert elements_status.get(element, False), f"Critical element '{element}' is not visible"

# def test_error_message_close_functionality(driver):
#     """
#     Test the error message close functionality.
#     
#     This test validates that error messages can be closed properly
#     and the UI returns to a clean state.
#     """
#     login_page = LoginPage(driver)
#     
#     # Trigger an error by using locked out user
#     login_page.login("locked_out_user", "secret_sauce")
#     
#     # Verify error is displayed
#     assert login_page.is_error_message_displayed(), "Error message should be displayed"
#     
#     # Close the error message
#     close_success = login_page.close_error_message()
#     
#     # Verify error message was closed (if close button exists)
#     if close_success:
#         assert not login_page.is_error_message_displayed(), "Error message should be closed"
