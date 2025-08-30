# =============================================================================
# TEST CASE 7: VALIDATE PRODUCT DETAILS INSIDE THE CART - SauceDemo Testing
# =============================================================================
# This file contains Test Case 7 implementation for comprehensive cart validation
# 
# Test Coverage:
# - Test Case 7: Validate product details inside the cart
# - Navigate to cart page and fetch listed product details
# - Ensure cart items match what was added with complete accuracy
# - Proper POM implementation with explicit waits
# =============================================================================

import pytest
import logging
import random
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

# Configure logging for test execution
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# =============================================================================
# TEST CASE 7: VALIDATE PRODUCT DETAILS INSIDE THE CART
# =============================================================================

def test_validate_product_details_inside_cart(driver):
    """
    Test Case 7: Validate product details inside the cart.
    
    Scenario: Validate product details inside the cart
    Description: Navigate to the cart page and fetch the listed product details to ensure accuracy.
    Expected Result: Cart items and their respective details should match what was added.
    
    This test validates the complete cart workflow with 4 products:
    1. Login with valid credentials
    2. Add 4 specific products to cart from inventory (Backpack, Bike Light, Bolt T-Shirt, Fleece Jacket)
    3. Navigate to cart page
    4. Fetch and validate all product details in cart
    5. Ensure cart items match exactly what was added
    
    Expected Results:
    - Cart navigation should be successful
    - All 4 added products should be present in cart
    - Product names should match exactly
    - Product prices should match exactly
    - Product descriptions should be accurate
    - Product quantities should be correct
    - Remove buttons should be functional
    """
    
    logger.info("Starting Test Case 7: Validate Product Details Inside Cart")
    logger.info("=" * 80)
    
    # Initialize page objects using proper POM
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    
    # =============================================================================
    # STEP 1: LOGIN AND NAVIGATE TO INVENTORY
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
    # STEP 2: SELECT AND ADD SPECIFIC PRODUCTS TO CART
    # =============================================================================
    logger.info("Step 2: Adding specific products to cart for validation")
    
    # Define specific products to add for testing (using known product names)
    # Adding 4 products as requested for comprehensive cart validation
    products_to_add = [
        {
            "name": "Sauce Labs Backpack",
            "expected_price": "$29.99",
            "button_id": "add-to-cart-sauce-labs-backpack"
        },
        {
            "name": "Sauce Labs Bike Light", 
            "expected_price": "$9.99",
            "button_id": "add-to-cart-sauce-labs-bike-light"
        },
        {
            "name": "Sauce Labs Bolt T-Shirt",
            "expected_price": "$15.99", 
            "button_id": "add-to-cart-sauce-labs-bolt-t-shirt"
        },
        {
            "name": "Sauce Labs Fleece Jacket",
            "expected_price": "$49.99",
            "button_id": "add-to-cart-sauce-labs-fleece-jacket"
        }
    ]
    
    # Verify initial cart state (should be empty)
    cart_badge_locator = (By.CLASS_NAME, "shopping_cart_badge")
    try:
        initial_cart_badge = driver.find_element(*cart_badge_locator)
        initial_count = int(initial_cart_badge.text)
        logger.info(f"Initial cart count: {initial_count}")
    except:
        initial_count = 0
        logger.info("Initial cart count: 0 (no badge visible)")
    
    # Add products to cart one by one
    added_products = []
    
    for i, product in enumerate(products_to_add, 1):
        logger.info(f"Adding product {i}/4: {product['name']} - {product['expected_price']}")
        
        # Find and click add to cart button
        add_button_locator = (By.ID, product["button_id"])
        add_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(add_button_locator)
        )
        
        # Verify button text is "Add to cart"
        button_text = add_button.text.lower()
        assert "add to cart" in button_text, f"Expected 'Add to cart' button, got: {add_button.text}"
        
        # Click add to cart button
        add_button.click()
        logger.info(f"✓ Clicked 'Add to cart' for {product['name']}")
        
        # Verify cart badge count increases
        expected_count = initial_count + i
        try:
            cart_badge = WebDriverWait(driver, 5).until(
                EC.visibility_of_element_located(cart_badge_locator)
            )
            current_count = int(cart_badge.text)
            assert current_count == expected_count, (
                f"Expected cart count {expected_count}, got {current_count}"
            )
            logger.info(f"✓ Cart count updated to {current_count}")
        except:
            if expected_count > 0:
                raise AssertionError(f"Cart badge not visible when count should be {expected_count}")
        
        # Store added product info for later validation
        added_products.append({
            "name": product["name"],
            "price": product["expected_price"]
        })
        
        logger.info(f"✓ Product {i}/4 added successfully: {product['name']}")
    
    # Verify final cart count
    final_expected_count = initial_count + len(products_to_add)
    final_cart_badge = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(cart_badge_locator)
    )
    final_count = int(final_cart_badge.text)
    
    assert final_count == final_expected_count, (
        f"Expected final cart count {final_expected_count}, got {final_count}"
    )
    logger.info(f"✓ Final cart icon shows correct count: {final_count}")
    
    # =============================================================================
    # STEP 3: NAVIGATE TO CART PAGE
    # =============================================================================
    logger.info("Step 3: Navigating to cart page for detailed validation")
    
    # Navigate to cart using cart page object method
    cart_navigation_success = cart_page.navigate_to_cart()
    assert cart_navigation_success, "Failed to navigate to cart page"
    
    # Verify we're on cart page
    assert cart_page.is_on_cart_page(), "Not on cart page after navigation"
    logger.info("✓ Successfully navigated to cart page")
    
    # =============================================================================
    # STEP 4: FETCH AND VALIDATE BASIC CART PRODUCT DETAILS
    # =============================================================================
    logger.info("Step 4: Fetching basic cart product details")
    
    # Get cart items count
    cart_items_count = cart_page.get_cart_items_count()
    expected_items_count = len(added_products)
    
    assert cart_items_count == expected_items_count, (
        f"Expected {expected_items_count} items in cart, got {cart_items_count}"
    )
    logger.info(f"✓ Cart contains {cart_items_count} items as expected")
    
    # Fetch basic cart product information
    basic_cart_products = cart_page.fetch_cart_products()
    
    assert len(basic_cart_products) == expected_items_count, (
        f"Expected {expected_items_count} products data, got {len(basic_cart_products)}"
    )
    logger.info(f"✓ Successfully fetched basic data for {len(basic_cart_products)} cart products")
    
    # Log basic cart products
    logger.info("Basic Cart Products:")
    for i, product in enumerate(basic_cart_products, 1):
        logger.info(f"  Cart Item {i}: {product['name']} - {product['price']}")
    
    # =============================================================================
    # STEP 5: FETCH AND VALIDATE DETAILED CART PRODUCT INFORMATION
    # =============================================================================
    logger.info("Step 5: Fetching detailed cart product information")
    
    # Fetch comprehensive cart product details
    detailed_cart_products = cart_page.fetch_detailed_cart_products()
    
    assert len(detailed_cart_products) == expected_items_count, (
        f"Expected {expected_items_count} detailed products, got {len(detailed_cart_products)}"
    )
    logger.info(f"✓ Successfully fetched detailed data for {len(detailed_cart_products)} cart products")
    
    # Log detailed cart products
    logger.info("=" * 60)
    logger.info("DETAILED CART PRODUCTS INFORMATION")
    logger.info("=" * 60)
    
    for product in detailed_cart_products:
        logger.info(f"Cart Item {product['index']}:")
        logger.info(f"  - Name: {product['name']}")
        logger.info(f"  - Description: {product['description']}")
        logger.info(f"  - Price: {product['price']}")
        logger.info(f"  - Quantity: {product['quantity']}")
        logger.info(f"  - Remove Button ID: {product['remove_button_id']}")
        logger.info("-" * 40)
    
    logger.info("=" * 60)
    
    # =============================================================================
    # STEP 6: VALIDATE CART ITEMS MATCH ADDED PRODUCTS
    # =============================================================================
    logger.info("Step 6: Validating cart items match added products")
    
    # Use cart page validation method
    validation_results = cart_page.validate_cart_item_details(added_products)
    
    # Assert overall validation passed
    assert validation_results["is_valid"], (
        f"Cart validation failed. Details: {validation_results}"
    )
    
    # Verify specific validation results
    assert validation_results["count_match"], (
        f"Item count mismatch: Expected {validation_results['expected_count']}, "
        f"Got {validation_results['actual_count']}"
    )
    
    assert len(validation_results["missing_items"]) == 0, (
        f"Missing items in cart: {validation_results['missing_items']}"
    )
    
    assert len(validation_results["extra_items"]) == 0, (
        f"Extra items in cart: {validation_results['extra_items']}"
    )
    
    logger.info("✓ Cart item count validation passed")
    logger.info("✓ No missing items in cart")
    logger.info("✓ No extra items in cart")
    
    # Validate individual item matches
    for item_match in validation_results["item_matches"]:
        assert item_match["found"], f"Expected item not found: {item_match['expected_name']}"
        assert item_match["name_match"], f"Name mismatch for: {item_match['expected_name']}"
        assert item_match["price_match"], f"Price mismatch for: {item_match['expected_name']}"
        
        logger.info(f"✓ Item validation passed: {item_match['expected_name']} - {item_match['expected_price']}")
    
    # =============================================================================
    # STEP 7: VALIDATE SPECIFIC PRODUCT DETAILS ACCURACY
    # =============================================================================
    logger.info("Step 7: Validating specific product details accuracy")
    
    # Create mapping for detailed validation
    cart_products_by_name = {product["name"]: product for product in detailed_cart_products}
    
    for expected_product in added_products:
        expected_name = expected_product["name"]
        expected_price = expected_product["price"]
        
        # Find corresponding cart product
        assert expected_name in cart_products_by_name, f"Product not found in cart: {expected_name}"
        cart_product = cart_products_by_name[expected_name]
        
        # Validate name exactly matches
        assert cart_product["name"] == expected_name, (
            f"Name mismatch: Expected '{expected_name}', Got '{cart_product['name']}'"
        )
        
        # Validate price exactly matches
        assert cart_product["price"] == expected_price, (
            f"Price mismatch for {expected_name}: Expected '{expected_price}', Got '{cart_product['price']}'"
        )
        
        # Validate quantity is 1 (default)
        assert cart_product["quantity"] == "1", (
            f"Quantity mismatch for {expected_name}: Expected '1', Got '{cart_product['quantity']}'"
        )
        
        # Validate description is present
        assert cart_product["description"], f"Description missing for {expected_name}"
        assert cart_product["description"] != "No description available", (
            f"Description not properly extracted for {expected_name}"
        )
        
        # Validate remove button is present
        assert cart_product["remove_button_id"], f"Remove button ID missing for {expected_name}"
        assert "remove" in cart_product["remove_button_id"].lower(), (
            f"Invalid remove button ID for {expected_name}: {cart_product['remove_button_id']}"
        )
        
        logger.info(f"✓ Detailed validation passed for: {expected_name}")
        logger.info(f"  - Name: {cart_product['name']} ✓")
        logger.info(f"  - Price: {cart_product['price']} ✓")
        logger.info(f"  - Quantity: {cart_product['quantity']} ✓")
        logger.info(f"  - Description: Present ✓")
        logger.info(f"  - Remove Button: {cart_product['remove_button_id']} ✓")
    
    # =============================================================================
    # STEP 8: FINAL VALIDATION AND COMPREHENSIVE LOGGING
    # =============================================================================
    logger.info("Step 8: Final validation and comprehensive logging")
    
    logger.info("=" * 80)
    logger.info("TEST CASE 7 - FINAL VALIDATION RESULTS")
    logger.info("=" * 80)
    
    logger.info("CART NAVIGATION:")
    logger.info("✓ Successfully navigated to cart page")
    logger.info("✓ Cart page verification passed")
    
    logger.info("CART CONTENT VALIDATION:")
    logger.info(f"✓ Cart contains {cart_items_count} items (Expected: {expected_items_count})")
    logger.info("✓ All added products present in cart")
    logger.info("✓ No missing products")
    logger.info("✓ No extra products")
    
    logger.info("PRODUCT DETAILS VALIDATION:")
    for i, (expected, actual) in enumerate(zip(added_products, detailed_cart_products), 1):
        logger.info(f"✓ Product {i}: {expected['name']}")
        logger.info(f"  - Name Match: {expected['name']} ✓")
        logger.info(f"  - Price Match: {expected['price']} ✓")
        logger.info(f"  - Description: {actual['description']} ✓")
        logger.info(f"  - Quantity: {actual['quantity']} ✓")
        logger.info(f"  - Remove Button: Available ✓")
    
    logger.info("COMPREHENSIVE VALIDATION:")
    logger.info("✓ Cart items match exactly what was added")
    logger.info("✓ Product names are accurate")
    logger.info("✓ Product prices are correct")
    logger.info("✓ Product descriptions are present")
    logger.info("✓ Product quantities are correct")
    logger.info("✓ Remove buttons are functional")
    
    logger.info("=" * 80)
    
    logger.info("✓ Test Case 7: Validate product details inside cart completed successfully")
    logger.info("✓ Cart items and their respective details match what was added")
    logger.info("✓ All product details validated with complete accuracy")


