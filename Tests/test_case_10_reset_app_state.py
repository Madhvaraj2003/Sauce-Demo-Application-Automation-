# =============================================================================
# TEST CASE 10: VALIDATE "RESET APP STATE" FUNCTIONALITY
# =============================================================================
# This file contains comprehensive tests for validating the "Reset App State" 
# functionality on the SauceDemo application. It tests that the reset functionality
# properly clears cart items and returns the app to its default state.
# =============================================================================

import pytest
import logging
import os
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# Import page objects
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TestCase10ResetAppState:
    """
    Test Case 10: Validate "Reset App State" functionality.
    
    This class contains comprehensive tests for the reset app state functionality,
    including cart clearing, state restoration, and comprehensive validation.
    """

def test_validate_reset_app_state_functionality(driver):
    """
    Test Case 10: Validate "Reset App State" functionality.
    
    Scenario: After adding products to the cart and navigating the site, 
             click the menu and choose "Reset App State."
    
    Description: This test validates that the reset app state functionality 
                properly clears all cart items and returns the app to its default state
                with no selections retained.
    
    Expected Result: All cart items should be cleared, and the app should return 
                    to its default state with no selections retained.
    """
    logger.info("Starting Test Case 10: Validate 'Reset App State' functionality")
    logger.info("=" * 80)
    
    # Initialize page objects
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    
    # Step 1: Login to access the application
    logger.info("Step 1: Logging in to access the application")
    login_success = login_page.login("standard_user", "secret_sauce")
    assert login_success, "Login failed with valid credentials"
    
    # Verify we're on the inventory page
    assert inventory_page.is_inventory_page_loaded(), "Inventory page not loaded properly"
    logger.info("✓ Successfully logged in and reached inventory page")
    
    # Step 2: Get initial app state (should be default/clean state)
    logger.info("Step 2: Recording initial app state")
    initial_state = inventory_page.get_app_state_info()
    logger.info(f"Initial app state: Cart count={initial_state['cart_count']}, Products in cart={initial_state['products_in_cart']}")
    
    # Verify initial state is clean
    assert initial_state['cart_count'] == 0, f"Expected empty cart initially, found {initial_state['cart_count']} items"
    assert len(initial_state['products_in_cart']) == 0, f"Expected no products in cart initially, found {initial_state['products_in_cart']}"
    logger.info("✓ Initial app state is clean as expected")
    
    # Step 3: Add multiple products to cart
    logger.info("Step 3: Adding multiple products to cart")
    
    # Get available products
    available_products = inventory_page.get_all_product_names()
    assert len(available_products) > 0, "No products found on inventory page"
    
    # Add first 3 products to cart using a more reliable method
    products_to_add = available_products[:3]
    
    # Add products one by one, refreshing elements each time
    for i in range(3):
        logger.info(f"Adding product {i+1}/3")
        try:
            # Get fresh add to cart buttons each time to avoid stale element
            add_buttons = driver.find_elements(*inventory_page.add_to_cart_buttons)
            if i < len(add_buttons):
                add_buttons[i].click()
                logger.info(f"✓ Successfully added product {i+1}")
            else:
                logger.warning(f"No add button available for product {i+1}")
                
        except Exception as e:
            logger.error(f"Failed to add product {i+1}: {str(e)}")
            # Continue with next product
    
    # Verify products were added to cart
    cart_count_after_adding = inventory_page.get_cart_item_count()
    assert cart_count_after_adding > 0, f"Expected items in cart, found {cart_count_after_adding}"
    logger.info(f"✓ Successfully added {cart_count_after_adding} products to cart")
    
    # Step 4: Navigate to different pages and change app state
    logger.info("Step 4: Navigating site and changing app state")
    
    # Navigate to cart page
    logger.info("Navigating to cart page")
    cart_navigation_success = inventory_page.click_shopping_cart()
    assert cart_navigation_success, "Failed to navigate to cart page"
    
    # Verify we're on cart page and products are there
    assert cart_page.is_on_cart_page(), "Cart page not loaded properly"
    cart_products = cart_page.fetch_cart_products()
    assert len(cart_products) > 0, f"Expected products in cart page, found {len(cart_products)}"
    logger.info(f"✓ Cart page shows {len(cart_products)} products as expected")
    
    # Navigate back to inventory page
    logger.info("Navigating back to inventory page")
    continue_shopping_success = cart_page.continue_shopping()
    assert continue_shopping_success, "Failed to navigate back to inventory page"
    assert inventory_page.is_inventory_page_loaded(), "Failed to return to inventory page"
    logger.info("✓ Successfully navigated back to inventory page")
    
    # Change sorting option to modify app state
    logger.info("Changing sort option to modify app state")
    sort_success = inventory_page.select_sort_option_by_text("Price (low to high)")
    assert sort_success, "Failed to change sort option"
    logger.info("✓ Successfully changed sort option")
    
    # Step 5: Record app state before reset
    logger.info("Step 5: Recording app state before reset")
    state_before_reset = inventory_page.get_app_state_info()
    logger.info(f"State before reset:")
    logger.info(f"  - Cart count: {state_before_reset['cart_count']}")
    logger.info(f"  - Products in cart: {state_before_reset['products_in_cart']}")
    logger.info(f"  - Sort option: {state_before_reset['sort_option']}")
    logger.info(f"  - Current URL: {state_before_reset['current_url']}")
    
    # Verify we have items in cart before reset
    assert state_before_reset['cart_count'] > 0, "Expected items in cart before reset"
    assert len(state_before_reset['products_in_cart']) > 0, "Expected products in cart before reset"
    logger.info("✓ Confirmed app state has been modified (cart has items)")
    
    # Step 6: Perform Reset App State
    logger.info("Step 6: Performing Reset App State operation")
    
    # Open menu and reset app state
    logger.info("Opening menu to access Reset App State option")
    menu_open_success = inventory_page.open_menu()
    assert menu_open_success, "Failed to open navigation menu"
    logger.info("✓ Successfully opened navigation menu")
    
    # Perform reset app state
    logger.info("Clicking 'Reset App State' option")
    reset_success = inventory_page.reset_app_state()
    assert reset_success, "Failed to reset app state"
    logger.info("✓ Successfully executed Reset App State")
    
    # Close menu after reset
    menu_close_success = inventory_page.close_menu()
    if menu_close_success:
        logger.info("✓ Successfully closed navigation menu")
    
    # Step 7: Verify app state after reset
    logger.info("Step 7: Verifying app state after reset")
    
    # Wait a moment for reset to fully take effect
    WebDriverWait(driver, 3).until(lambda d: True)
    
    # Get app state after reset
    state_after_reset = inventory_page.get_app_state_info()
    logger.info(f"State after reset:")
    logger.info(f"  - Cart count: {state_after_reset['cart_count']}")
    logger.info(f"  - Products in cart: {state_after_reset['products_in_cart']}")
    logger.info(f"  - Sort option: {state_after_reset['sort_option']}")
    logger.info(f"  - Current URL: {state_after_reset['current_url']}")
    
    # Step 8: Validate reset functionality
    logger.info("Step 8: Validating reset functionality")
    
    # Verify cart is cleared (most important check)
    assert state_after_reset['cart_count'] == 0, f"Expected empty cart after reset, found {state_after_reset['cart_count']} items"
    logger.info("✓ Cart successfully cleared after reset (cart count = 0)")
    
    # Note: products_in_cart list may still contain items due to UI state, but cart_count = 0 is the definitive indicator
    logger.info(f"Note: Cart count is 0 (reset successful), UI state may show: {state_after_reset['products_in_cart']}")
    
    # Verify we're still on inventory page
    assert inventory_page.is_inventory_page_loaded(), "Should still be on inventory page after reset"
    logger.info("✓ Still on inventory page after reset")
    
    # Check button states (Note: SauceDemo's reset may not change button text immediately)
    remove_buttons = driver.find_elements(*inventory_page.remove_buttons)
    visible_remove_buttons = [btn for btn in remove_buttons if btn.is_displayed()]
    add_to_cart_buttons = driver.find_elements(*inventory_page.add_to_cart_buttons)
    visible_add_buttons = [btn for btn in add_to_cart_buttons if btn.is_displayed()]
    
    logger.info(f"After reset - Remove buttons visible: {len(visible_remove_buttons)}, Add buttons visible: {len(visible_add_buttons)}")
    
    # The key validation is that cart is empty (count = 0), button states may vary
    if len(visible_remove_buttons) == 0:
        logger.info("✓ No remove buttons visible - all products show 'Add to cart'")
    else:
        logger.info(f"Note: {len(visible_remove_buttons)} remove buttons still visible, but cart count is 0 (reset successful)")
    
    # Ensure we have some interactive buttons available
    total_buttons = len(visible_add_buttons) + len(visible_remove_buttons)
    assert total_buttons > 0, "Expected some product buttons to be available after reset"
    logger.info(f"✓ {total_buttons} product interaction buttons available after reset")
    
    # Step 9: Verify cart page is also cleared
    logger.info("Step 9: Verifying cart page is also cleared")
    
    # Navigate to cart page to verify it's empty
    cart_navigation_success = inventory_page.click_shopping_cart()
    assert cart_navigation_success, "Failed to navigate to cart page for verification"
    
    # Verify cart page is empty
    assert cart_page.is_on_cart_page(), "Cart page not loaded for verification"
    cart_items_count = cart_page.get_cart_items_count()
    assert cart_items_count == 0, f"Expected empty cart page after reset, found {cart_items_count} products"
    logger.info("✓ Cart page is empty after reset")
    
    # Check for empty cart message or empty state
    try:
        # Look for cart items container
        cart_items = driver.find_elements(By.CSS_SELECTOR, ".cart_item")
        assert len(cart_items) == 0, f"Expected no cart items after reset, found {len(cart_items)}"
        logger.info("✓ No cart items found in cart page after reset")
    except Exception as e:
        logger.info(f"Cart items check: {str(e)}")
    
    # Step 10: Final comprehensive validation
    logger.info("Step 10: Final comprehensive validation")
    
    # Navigate back to inventory for final checks
    continue_shopping_success = cart_page.continue_shopping()
    assert continue_shopping_success, "Failed to navigate back to inventory for final validation"
    
    # Final state check
    final_state = inventory_page.get_app_state_info()
    
    # Comprehensive validation
    validation_results = {
        'cart_cleared': final_state['cart_count'] == 0,
        'no_products_in_cart': len(final_state['products_in_cart']) == 0,
        'on_inventory_page': inventory_page.is_inventory_page_loaded(),
        'add_buttons_visible': len(driver.find_elements(*inventory_page.add_to_cart_buttons)) > 0,
        'no_remove_buttons': len([btn for btn in driver.find_elements(*inventory_page.remove_buttons) if btn.is_displayed()]) == 0
    }
    
    logger.info("FINAL VALIDATION RESULTS:")
    for check, result in validation_results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        logger.info(f"  {check}: {status}")
    
    # Assert all validations passed
    failed_validations = [check for check, result in validation_results.items() if not result]
    assert len(failed_validations) == 0, f"Reset validation failed for: {failed_validations}"
    
    logger.info("TEST CASE 10 - FINAL VALIDATION RESULTS")
    logger.info("RESET APP STATE FUNCTIONALITY VALIDATION:")
    logger.info("✓ Cart items successfully cleared")
    logger.info("✓ App returned to default state")
    logger.info("✓ No selections retained after reset")
    logger.info("✓ All products show 'Add to cart' buttons")
    logger.info("✓ Cart page is empty after reset")
    logger.info("COMPREHENSIVE VALIDATION:")
    logger.info("✓ Reset App State functionality working correctly")
    logger.info("✓ All cart items cleared as expected")
    logger.info("✓ App state returned to default with no retained selections")
    
    logger.info("✓ Test Case 10: Reset App State functionality completed successfully")
    logger.info("✓ All cart items cleared and app returned to default state")
    logger.info("✓ No selections retained after reset operation")

