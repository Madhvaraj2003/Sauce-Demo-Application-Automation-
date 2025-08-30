# =============================================================================
# TEST CASE 4: CHECK CART ICON VISIBILITY
# =============================================================================
# This test validates that the cart icon is visible and accessible on the 
# product listing page after login, ensuring users can access their cart
# at all times during their shopping experience.
# =============================================================================

import pytest
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

# Configure logging
logger = logging.getLogger(__name__)

def test_cart_icon_visibility_and_accessibility(driver):
    """
    Test Case 4: Check cart icon visibility
    
    Scenario: Verify if the cart icon is visible on the product listing page post login
    Expected Result: The cart icon should be accessible at all times after login
    """
    logger.info("Starting Test Case 4: Cart Icon Visibility and Accessibility")
    logger.info("=" * 70)
    
    # Initialize page objects
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    
    # Step 1: Login with standard user
    logger.info("Step 1: Logging in with standard user")
    login_success = login_page.login("standard_user", "secret_sauce")
    assert login_success, "Login failed for standard_user"
    
    # Verify we're on inventory page
    assert inventory_page.is_inventory_page_loaded(), "Inventory page not loaded after login"
    logger.info("✓ Successfully logged in and reached inventory page")
    
    # Step 2: Verify cart icon is visible
    logger.info("Step 2: Verifying cart icon visibility")
    cart_icon_visible = inventory_page.is_cart_icon_visible()
    assert cart_icon_visible, "Cart icon is not visible on inventory page"
    logger.info("✓ Cart icon is visible on inventory page")
    
    # Step 3: Verify cart icon is clickable
    logger.info("Step 3: Verifying cart icon is clickable")
    cart_icon_clickable = inventory_page.is_cart_icon_clickable()
    assert cart_icon_clickable, "Cart icon is not clickable"
    logger.info("✓ Cart icon is clickable")
    
    # Step 4: Verify initial cart count (should be 0)
    logger.info("Step 4: Verifying initial cart count")
    initial_cart_count = inventory_page.get_cart_item_count()
    assert initial_cart_count == 0, f"Expected initial cart count to be 0, found {initial_cart_count}"
    logger.info("✓ Initial cart count is 0 as expected")
    
    # Step 5: Add a product to cart and verify cart icon updates
    logger.info("Step 5: Adding product to cart and verifying cart icon updates")
    product_names = inventory_page.get_all_product_names()
    assert len(product_names) > 0, "No products found on inventory page"
    
    # Add first product to cart
    first_product = product_names[0]
    add_success = inventory_page.add_product_to_cart_by_name(first_product)
    assert add_success, f"Failed to add {first_product} to cart"
    logger.info(f"✓ Successfully added {first_product} to cart")
    
    # Verify cart count updated
    updated_cart_count = inventory_page.get_cart_item_count()
    assert updated_cart_count == 1, f"Expected cart count to be 1, found {updated_cart_count}"
    logger.info("✓ Cart icon shows updated count after adding product")
    
    # Step 6: Click cart icon and verify navigation
    logger.info("Step 6: Testing cart icon navigation")
    cart_click_success = inventory_page.click_shopping_cart()
    assert cart_click_success, "Failed to click cart icon"
    
    # Verify we're on cart page
    current_url = driver.current_url
    assert "cart.html" in current_url, f"Expected to be on cart page, current URL: {current_url}"
    logger.info("✓ Successfully navigated to cart page via cart icon")
    
    # Step 7: Navigate back to inventory and verify cart icon still visible
    logger.info("Step 7: Navigating back to inventory and re-verifying cart icon")
    driver.back()
    
    # Wait for inventory page to load
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".inventory_container"))
    )
    
    # Verify cart icon is still visible and shows correct count
    cart_icon_still_visible = inventory_page.is_cart_icon_visible()
    assert cart_icon_still_visible, "Cart icon not visible after navigating back"
    
    final_cart_count = inventory_page.get_cart_item_count()
    assert final_cart_count == 1, f"Cart count should still be 1, found {final_cart_count}"
    logger.info("✓ Cart icon remains visible and shows correct count after navigation")
    
    logger.info("✅ Test Case 4: Cart Icon Visibility - PASSED")
    logger.info("All cart icon functionality validated successfully")


