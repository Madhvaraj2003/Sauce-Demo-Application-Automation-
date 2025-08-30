# =============================================================================
# TEST CASE 5: RANDOM SELECTION OF PRODUCTS AND DATA EXTRACTION
# =============================================================================
# This test randomly selects 4 out of the 6 listed products and fetches their
# names and prices, validating the product data extraction functionality.
# =============================================================================

import pytest
import logging
import random
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

# Configure logging
logger = logging.getLogger(__name__)

def test_random_product_selection_and_data_extraction(driver):
    """
    Test Case 5: Random selection of products and data extraction
    
    Scenario: Randomly select 4 out of the 6 listed products and fetch their names and prices
    Expected Result: Selected product data should be logged or displayed accurately
    """
    logger.info("Starting Test Case 5: Random Product Selection and Data Extraction")
    logger.info("=" * 75)
    
    # Initialize page objects
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    
    # Step 1: Login with standard user
    logger.info("Step 1: Logging in with standard user")
    login_success = login_page.login("standard_user", "secret_sauce")
    assert login_success, "Login failed for standard_user"
    
    # Verify inventory page is loaded
    assert inventory_page.is_inventory_page_loaded(), "Inventory page not loaded after login"
    logger.info("✓ Successfully logged in and reached inventory page")
    
    # Step 2: Get all available products
    logger.info("Step 2: Retrieving all available products")
    all_product_names = inventory_page.get_all_product_names()
    all_product_prices = inventory_page.get_all_product_prices()
    
    # Validate we have products
    assert len(all_product_names) >= 4, f"Expected at least 4 products, found {len(all_product_names)}"
    assert len(all_product_prices) >= 4, f"Expected at least 4 product prices, found {len(all_product_prices)}"
    assert len(all_product_names) == len(all_product_prices), "Mismatch between product names and prices count"
    
    logger.info(f"✓ Found {len(all_product_names)} products available")
    
    # Log all available products
    logger.info("Available products:")
    for i, (name, price) in enumerate(zip(all_product_names, all_product_prices), 1):
        logger.info(f"  {i}. {name} - {price}")
    
    # Step 3: Randomly select 4 products
    logger.info("Step 3: Randomly selecting 4 products")
    
    # Create list of product indices
    product_indices = list(range(len(all_product_names)))
    
    # Randomly select 4 indices
    selected_indices = random.sample(product_indices, min(4, len(product_indices)))
    selected_indices.sort()  # Sort for consistent logging
    
    # Extract selected product data
    selected_products = []
    for index in selected_indices:
        product_data = {
            'index': index + 1,
            'name': all_product_names[index],
            'price': all_product_prices[index]
        }
        selected_products.append(product_data)
    
    logger.info(f"✓ Randomly selected {len(selected_products)} products:")
    for product in selected_products:
        logger.info(f"  {product['index']}. {product['name']} - {product['price']}")
    
    # Step 4: Validate selected product data
    logger.info("Step 4: Validating selected product data")
    
    for product in selected_products:
        # Validate product name is not empty
        assert product['name'].strip(), f"Product name is empty for index {product['index']}"
        
        # Validate price format (should start with $)
        assert product['price'].startswith('$'), f"Price format invalid for {product['name']}: {product['price']}"
        
        # Validate price is a valid number
        price_value = product['price'].replace('$', '')
        try:
            float(price_value)
        except ValueError:
            assert False, f"Price is not a valid number for {product['name']}: {product['price']}"
        
        logger.info(f"✓ Validated data for: {product['name']}")
    
    # Step 5: Extract additional product details for selected products
    logger.info("Step 5: Extracting additional product details")
    
    detailed_product_info = []
    for product in selected_products:
        # Get product description
        try:
            description = inventory_page.get_product_description_by_name(product['name'])
            product['description'] = description
            logger.info(f"✓ Retrieved description for {product['name']}")
        except Exception as e:
            logger.warning(f"Could not retrieve description for {product['name']}: {str(e)}")
            product['description'] = "Description not available"
        
        detailed_product_info.append(product)
    
    # Step 6: Log final selected product data
    logger.info("Step 6: Final selected product data summary")
    logger.info("-" * 60)
    
    for i, product in enumerate(detailed_product_info, 1):
        logger.info(f"Selected Product {i}:")
        logger.info(f"  Name: {product['name']}")
        logger.info(f"  Price: {product['price']}")
        logger.info(f"  Description: {product['description']}")
        logger.info("-" * 40)
    
    # Step 7: Validate data extraction accuracy
    logger.info("Step 7: Final validation of data extraction accuracy")
    
    # Ensure we have exactly 4 products (or less if fewer available)
    expected_count = min(4, len(all_product_names))
    assert len(selected_products) == expected_count, f"Expected {expected_count} products, got {len(selected_products)}"
    
    # Ensure all selected products have valid data
    for product in selected_products:
        assert product['name'], "Product name should not be empty"
        assert product['price'], "Product price should not be empty"
        assert '$' in product['price'], "Product price should contain $ symbol"
    
    logger.info(f"✓ Successfully extracted and validated data for {len(selected_products)} randomly selected products")
    logger.info("✅ Test Case 5: Random Product Selection and Data Extraction - PASSED")
    
    # Log final summary
    logger.info(f"✅ Test completed successfully with {len(selected_products)} products selected")


