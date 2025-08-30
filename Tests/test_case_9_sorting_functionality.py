# =============================================================================
# TEST CASE 9: VALIDATE SORTING FUNCTIONALITY ON PRODUCTS PAGE
# =============================================================================
# This file contains comprehensive tests for validating the sorting functionality
# on the SauceDemo products/inventory page. It tests all available sort options
# and verifies that products are correctly sorted according to the selected criteria.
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

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TestCase9SortingFunctionality:
    """
    Test Case 9: Validate sorting functionality on the products page.
    
    This class contains comprehensive tests for product sorting functionality,
    including all available sort options and verification of correct sorting behavior.
    """

def test_validate_all_sorting_options(driver):
    """
    Test Case 9: Validate sorting functionality on the products page.
    
    Scenario: Change the sorting option (e.g., "Price (low to high)", "Name (Z to A)") 
             from the sort dropdown and verify that the product list updates accordingly.
    
    Description: This test validates all available sorting options on the products page
                and verifies that products are correctly sorted according to each criteria.
    
    Expected Result: Products should be sorted based on the selected criteria, 
                    and the display order should reflect the expected sort behavior.
    """
    logger.info("Starting Test Case 9: Validate sorting functionality on products page")
    logger.info("=" * 80)
    
    # Initialize page objects
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    
    # Step 1: Login to access the inventory page
    logger.info("Step 1: Logging in to access inventory page")
    login_success = login_page.login("standard_user", "secret_sauce")
    assert login_success, "Login failed with valid credentials"
    
    # Verify we're on the inventory page
    assert inventory_page.is_inventory_page_loaded(), "Inventory page not loaded properly"
    logger.info("✓ Successfully logged in and reached inventory page")
    
    # Step 2: Get available sort options
    logger.info("Step 2: Retrieving available sort options")
    available_sort_options = inventory_page.get_available_sort_options()
    assert len(available_sort_options) > 0, "No sort options found"
    
    logger.info(f"✓ Found {len(available_sort_options)} sort options:")
    for option in available_sort_options:
        logger.info(f"  - {option['text']} (value: {option['value']})")
    
    # Step 3: Get initial product list for comparison
    logger.info("Step 3: Getting initial product list")
    initial_products = inventory_page.get_all_product_details()
    assert len(initial_products) > 0, "No products found on inventory page"
    logger.info(f"✓ Found {len(initial_products)} products on inventory page")
    
    # Step 4: Test each sorting option
    logger.info("Step 4: Testing each sorting option")
    
    # Define sort test cases with expected behavior
    sort_test_cases = [
        {
            'option_text': 'Name (A to Z)',
            'option_value': 'az',
            'expected_type': 'name_asc',
            'description': 'Sort products by name in ascending order (A to Z)'
        },
        {
            'option_text': 'Name (Z to A)',
            'option_value': 'za',
            'expected_type': 'name_desc',
            'description': 'Sort products by name in descending order (Z to A)'
        },
        {
            'option_text': 'Price (low to high)',
            'option_value': 'lohi',
            'expected_type': 'price_asc',
            'description': 'Sort products by price in ascending order (low to high)'
        },
        {
            'option_text': 'Price (high to low)',
            'option_value': 'hilo',
            'expected_type': 'price_desc',
            'description': 'Sort products by price in descending order (high to low)'
        }
    ]
    
    sorting_results = []
    
    for i, test_case in enumerate(sort_test_cases, 1):
        logger.info(f"Testing sort option {i}/{len(sort_test_cases)}: {test_case['option_text']}")
        logger.info(f"Description: {test_case['description']}")
        
        # Apply sorting and verify
        sort_result = inventory_page.sort_and_verify(
            test_case['option_text'], 
            test_case['expected_type']
        )
        
        # Validate sorting was successful
        assert sort_result['sort_applied'], f"Failed to apply sort option: {test_case['option_text']}"
        assert sort_result['success'], f"Sorting verification failed for: {test_case['option_text']}"
        
        # Log detailed results
        verification = sort_result['verification']
        logger.info(f"✓ Sort option applied successfully: {test_case['option_text']}")
        logger.info(f"✓ Verification result: {verification['details']}")
        
        # Log product order for verification
        products_after = sort_result['products_after']
        if test_case['expected_type'].startswith('name'):
            sort_data = [p['name'] for p in products_after]
            logger.info(f"Product names in order: {sort_data}")
        else:  # price sorting
            sort_data = [(p['name'], p['price']) for p in products_after]
            logger.info(f"Products by price: {sort_data}")
        
        sorting_results.append({
            'test_case': test_case,
            'result': sort_result,
            'success': sort_result['success']
        })
        
        logger.info(f"✓ Sort test {i} completed successfully")
        logger.info("-" * 60)
    
    # Step 5: Verify all sorting options worked correctly
    logger.info("Step 5: Final validation of all sorting tests")
    
    successful_sorts = [r for r in sorting_results if r['success']]
    failed_sorts = [r for r in sorting_results if not r['success']]
    
    logger.info(f"Sorting test summary:")
    logger.info(f"✓ Successful sorts: {len(successful_sorts)}/{len(sort_test_cases)}")
    
    if failed_sorts:
        logger.error(f"✗ Failed sorts: {len(failed_sorts)}")
        for failed in failed_sorts:
            logger.error(f"  - {failed['test_case']['option_text']}: {failed['result'].get('error', 'Unknown error')}")
    
    # Assert all sorting tests passed
    assert len(failed_sorts) == 0, f"Some sorting tests failed: {[f['test_case']['option_text'] for f in failed_sorts]}"
    
    # Step 6: Test default sorting behavior
    logger.info("Step 6: Testing default sorting behavior")
    current_sort = inventory_page.get_current_sort_option()
    logger.info(f"Current sort option after tests: {current_sort['text']}")
    
    # Step 7: Final comprehensive validation
    logger.info("Step 7: Final comprehensive validation")
    logger.info("TEST CASE 9 - FINAL VALIDATION RESULTS")
    logger.info("SORTING FUNCTIONALITY VALIDATION:")
    logger.info(f"✓ All {len(sort_test_cases)} sort options tested successfully")
    logger.info("✓ Sort dropdown functionality working correctly")
    logger.info("✓ Product list updates correctly for each sort option")
    logger.info("✓ Sort order verification passed for all options")
    logger.info("COMPREHENSIVE VALIDATION:")
    logger.info("✓ Products sorted based on selected criteria")
    logger.info("✓ Display order reflects expected sort behavior")
    logger.info("✓ All sorting requirements validated with complete accuracy")
    
    logger.info("✓ Test Case 9: Validate sorting functionality completed successfully")
    logger.info("✓ Products are sorted based on selected criteria")
    logger.info("✓ Display order reflects expected sort behavior")
    logger.info("✓ All sorting requirements validated with complete accuracy")

