# =============================================================================
# TEST CASE 6: ADD SELECTED PRODUCTS TO CART AND VALIDATE
# =============================================================================
# This test adds the randomly selected products into the cart and verifies
# that the cart item count matches the expected number of added products.
# =============================================================================

import pytest
import logging
import random
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

# Configure logging
logger = logging.getLogger(__name__)

def test_add_selected_products_to_cart_and_validate(driver):
    """
    Test Case 6: Add selected products to cart and validate
    
    Scenario: Add the 4 randomly selected products into the cart and verify the cart item count matches
    Expected Result: Cart icon should show a count of 4, and added items should be listed
    """
    logger.info("Starting Test Case 6: Add Selected Products to Cart and Validate")
    logger.info("=" * 75)
    
    # Initialize page objects
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    
    # Step 1: Login with standard user
    logger.info("Step 1: Logging in with standard user")
    login_success = login_page.login("standard_user", "secret_sauce")
    assert login_success, "Login failed for standard_user"
    
    # Verify inventory page is loaded
    assert inventory_page.is_inventory_page_loaded(), "Inventory page not loaded after login"
    logger.info("✓ Successfully logged in and reached inventory page")
    
    # Step 2: Get all available products and randomly select 4
    logger.info("Step 2: Randomly selecting 4 products to add to cart")
    all_product_names = inventory_page.get_all_product_names()
    all_product_prices = inventory_page.get_all_product_prices()
    
    # Validate we have products
    assert len(all_product_names) >= 4, f"Expected at least 4 products, found {len(all_product_names)}"
    logger.info(f"✓ Found {len(all_product_names)} products available")
    
    # Randomly select 4 products
    products_to_add = random.sample(all_product_names, min(4, len(all_product_names)))
    logger.info(f"✓ Randomly selected {len(products_to_add)} products to add:")
    for i, product in enumerate(products_to_add, 1):
        logger.info(f"  {i}. {product}")
    
    # Step 3: Verify initial cart state
    logger.info("Step 3: Verifying initial cart state")
    initial_cart_count = inventory_page.get_cart_item_count()
    assert initial_cart_count == 0, f"Expected initial cart count to be 0, found {initial_cart_count}"
    logger.info("✓ Initial cart count is 0 as expected")
    
    # Step 4: Add selected products to cart one by one
    logger.info("Step 4: Adding selected products to cart")
    added_products = []
    
    for i, product_name in enumerate(products_to_add, 1):
        logger.info(f"Adding product {i}/{len(products_to_add)}: {product_name}")
        
        # Add product to cart
        add_success = inventory_page.add_product_to_cart_by_name(product_name)
        assert add_success, f"Failed to add {product_name} to cart"
        
        # Verify cart count increased
        current_cart_count = inventory_page.get_cart_item_count()
        expected_count = i
        assert current_cart_count == expected_count, f"Expected cart count {expected_count}, found {current_cart_count}"
        
        added_products.append(product_name)
        logger.info(f"✓ Successfully added {product_name} to cart (Cart count: {current_cart_count})")
    
    # Step 5: Verify final cart count
    logger.info("Step 5: Verifying final cart count")
    final_cart_count = inventory_page.get_cart_item_count()
    expected_final_count = len(products_to_add)
    assert final_cart_count == expected_final_count, f"Expected final cart count {expected_final_count}, found {final_cart_count}"
    logger.info(f"✓ Final cart count is {final_cart_count} as expected")
    
    # Step 6: Verify cart icon shows correct count
    logger.info("Step 6: Verifying cart icon displays correct count")
    cart_icon_visible = inventory_page.is_cart_icon_visible()
    assert cart_icon_visible, "Cart icon should be visible"
    
    cart_badge_count = inventory_page.get_cart_item_count()
    assert cart_badge_count == len(added_products), f"Cart badge should show {len(added_products)}, shows {cart_badge_count}"
    logger.info(f"✓ Cart icon correctly displays count: {cart_badge_count}")
    
    # Step 7: Navigate to cart page and verify products are listed
    logger.info("Step 7: Navigating to cart page to verify added products")
    cart_navigation_success = inventory_page.click_shopping_cart()
    assert cart_navigation_success, "Failed to navigate to cart page"
    
    # Verify we're on cart page
    assert cart_page.is_on_cart_page(), "Not on cart page after clicking cart icon"
    logger.info("✓ Successfully navigated to cart page")
    
    # Step 8: Verify products are listed in cart
    logger.info("Step 8: Verifying products are correctly listed in cart")
    cart_products = cart_page.fetch_cart_products()
    cart_product_names = [product['name'] for product in cart_products]
    
    # Verify count matches
    assert len(cart_products) == len(added_products), f"Expected {len(added_products)} products in cart, found {len(cart_products)}"
    logger.info(f"✓ Cart contains {len(cart_products)} products as expected")
    
    # Verify all added products are in cart
    for product_name in added_products:
        assert product_name in cart_product_names, f"Product {product_name} not found in cart"
        logger.info(f"✓ Confirmed {product_name} is in cart")
    
    # Step 9: Verify no extra products in cart
    logger.info("Step 9: Verifying no unexpected products in cart")
    for cart_product_name in cart_product_names:
        assert cart_product_name in added_products, f"Unexpected product {cart_product_name} found in cart"
    
    logger.info("✓ No unexpected products found in cart")
    
    # Step 10: Log final cart summary
    logger.info("Step 10: Final cart summary")
    logger.info("-" * 50)
    logger.info(f"Total products added: {len(added_products)}")
    logger.info(f"Cart count displayed: {final_cart_count}")
    logger.info(f"Products in cart: {len(cart_products)}")
    logger.info("Cart contents:")
    for i, product in enumerate(cart_products, 1):
        logger.info(f"  {i}. {product['name']} - {product['price']}")
    logger.info("-" * 50)
    
    logger.info("✅ Test Case 6: Add Selected Products to Cart and Validate - PASSED")
    logger.info("All products successfully added to cart and validated")
    
    # Log final summary
    logger.info(f"✅ Test completed successfully with {len(added_products)} products added to cart")


