# Automated Testing of E-commerce Web Application

## 🎯 Project Objective

This project automates the testing of the SauceDemo e-commerce web application (https://www.saucedemo.com/), ensuring core functionalities like login, product selection, cart operations, and checkout processes work as expected. The automation framework simulates real user interactions and validates web behavior through structured test scenarios.

## 🏗️ Project Architecture

### Framework Structure
```
Ecommerce Task/
├── pages/                      # Page Object Model implementations
│   ├── __init__.py
│   ├── base_page.py           # Base class with common functionality
│   ├── login_page.py          # Login page interactions
│   ├── inventory_page.py      # Product listing page interactions
│   ├── cart_page.py           # Shopping cart page interactions
│   └── checkout_page.py       # Checkout process interactions
├── Tests/                      # Test case implementations
│   ├── __init__.py
│   ├── conftest.py            # Pytest configuration and fixtures
│   ├── test_case_1_login_users.py
│   ├── test_case_2_invalid_credentials.py
│   ├── test_case_3_logout_functionality.py
│   ├── test_case_4_cart_icon_visibility.py
│   ├── test_case_5_random_product_selection.py
│   ├── test_case_6_add_products_to_cart.py
│   ├── test_case_7_validate_cart_details.py
│   ├── test_case_8_complete_checkout.py
│   ├── test_case_9_sorting_functionality.py
│   └── test_case_10_reset_app_state.py
├── screenshots/               # Test execution screenshots
├── requirements.txt          # Python dependencies
└── README.md                # Project documentation
```

### Design Patterns Used
- **Page Object Model (POM)**: Separates page elements and actions from test logic
- **Factory Pattern**: WebDriver initialization in conftest.py
- **Singleton Pattern**: Logging configuration
- **Strategy Pattern**: Different test scenarios for various user types

## 🚀 Features

### Core Functionalities Tested
1. **Multi-User Login Testing** - Various predefined users with different access levels
2. **Security Validation** - Invalid credentials and authorization testing
3. **Session Management** - Logout functionality validation
4. **UI Component Verification** - Cart icon visibility and accessibility
5. **Dynamic Product Interaction** - Random product selection and data extraction
6. **Cart Management** - Add products, validate counts, and verify details
7. **End-to-End Checkout** - Complete purchase flow with order validation
8. **Sorting Functionality** - Product list sorting validation
9. **State Management** - Reset app state functionality
10. **Visual Validation** - Screenshot capture for critical workflows

### Technical Features
- **Cross-browser Support** - Chrome WebDriver with extensible architecture
- **Dynamic Waits** - Intelligent waiting strategies for enhanced stability
- **Data-driven Testing** - Parameterized tests with various data sets
- **Exception Handling** - Robust error handling and recovery mechanisms
- **Comprehensive Logging** - Detailed execution logs for debugging
- **Screenshot Capture** - Automatic screenshots on failures and key steps
- **Parallel Execution Ready** - Framework supports parallel test execution

## 📋 Test Suite Overview

### Test Case 1: Login with Various Predefined Users
- **Scenario**: Login with different user types (standard, performance_glitch, locked_out, etc.)
- **Validation**: User access levels and system responses
- **Coverage**: 6 different user types with positive and negative scenarios

### Test Case 2: Login with Invalid Credentials
- **Scenario**: Attempt login with non-standard credentials
- **Validation**: Proper error handling and access denial
- **Coverage**: Multiple invalid credential combinations

### Test Case 3: Validate Logout Functionality
- **Scenario**: Verify logout button visibility and functionality
- **Validation**: Proper session termination and redirect to login
- **Coverage**: Complete logout workflow validation

### Test Case 4: Check Cart Icon Visibility
- **Scenario**: Verify cart icon accessibility post-login
- **Validation**: Cart icon presence and clickability
- **Coverage**: UI component validation across different pages

### Test Case 5: Random Selection of Products and Data Extraction
- **Scenario**: Randomly select 4 out of 6 products and extract details
- **Validation**: Accurate product data extraction and logging
- **Coverage**: Dynamic product selection with data validation

### Test Case 6: Add Selected Products to Cart and Validate
- **Scenario**: Add randomly selected products to cart
- **Validation**: Cart count accuracy and item listing
- **Coverage**: Cart functionality with multiple products

### Test Case 7: Validate Product Details Inside Cart
- **Scenario**: Navigate to cart and verify product details
- **Validation**: Cart item accuracy against added products
- **Coverage**: Detailed cart content validation

### Test Case 8: Complete Checkout and Validate Order
- **Scenario**: Full checkout process with order completion
- **Validation**: Order summary accuracy and confirmation
- **Coverage**: End-to-end purchase workflow

### Test Case 9: Validate Sorting Functionality
- **Scenario**: Test product sorting options
- **Validation**: Correct sort order implementation
- **Coverage**: All available sorting criteria

### Test Case 10: Validate "Reset App State" Functionality
- **Scenario**: Reset application state after cart modifications
- **Validation**: Complete state reset and cart clearing
- **Coverage**: State management and reset functionality

## 🛠️ Technology Stack

- **Programming Language**: Python 3.13+
- **Testing Framework**: Pytest
- **Web Automation**: Selenium WebDriver
- **Browser**: Chrome (ChromeDriver)
- **Design Pattern**: Page Object Model
- **Reporting**: Pytest HTML Reports, Allure Reports
- **Logging**: Python logging module
- **Dependencies Management**: pip + requirements.txt

## 📦 Installation & Setup

### Prerequisites
- Python 3.13 or higher
- Chrome browser installed
- Git (for cloning repository)

### Installation Steps

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd "Ecommerce Task"
   ```

2. **Create Virtual Environment** (Recommended)
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify ChromeDriver**
   - ChromeDriver is automatically managed by selenium-manager
   - Ensure Chrome browser is installed and updated

## 🚀 Usage

### Running All Tests
```bash
# Run all test cases
pytest Tests/ -v

# Run with HTML report
pytest Tests/ -v --html=reports/report.html --self-contained-html

# Run with Allure reporting
pytest Tests/ -v --alluredir=allure-results
allure serve allure-results
```

### Running Specific Test Cases
```bash
# Run specific test case
pytest Tests/test_case_1_login_users.py -v

# Run specific test method
pytest Tests/test_case_10_reset_app_state.py::test_validate_reset_app_state_functionality -v

# Run tests with specific markers
pytest -m "login" -v
```

### Running Tests with Different Options
```bash
# Run tests in parallel (if pytest-xdist installed)
pytest Tests/ -n 4 -v

# Run tests with detailed output
pytest Tests/ -v -s

# Run tests with coverage
pytest Tests/ --cov=pages --cov-report=html
```

### Screenshot and Logging
- Screenshots are automatically captured on test failures
- Execution logs are generated with detailed information
- Screenshots saved in `screenshots/` directory
- Logs include timestamps and detailed step information

## 📊 Test Execution Reports

### Report Types Available
1. **Pytest HTML Reports** - Comprehensive test execution summary
2. **Allure Reports** - Interactive and detailed reporting
3. **Console Logs** - Real-time execution feedback
4. **Screenshot Evidence** - Visual validation of test steps

### Sample Test Execution
```bash
# Example output
Tests/test_case_10_reset_app_state.py::test_validate_reset_app_state_functionality PASSED [100%]

========================= 4 passed in 171.18s =========================
```

## 🔧 Configuration

### Browser Configuration
- Default: Chrome browser with maximized window
- Configurable through `conftest.py`
- Supports headless mode for CI/CD integration

### Test Data Configuration
- User credentials defined in test files
- Product selection randomized for realistic testing
- Configurable timeouts and wait conditions

### Environment Configuration
- Base URL: https://www.saucedemo.com/
- Default timeout: 10 seconds
- Screenshot directory: `screenshots/`

## 🏆 Best Practices Implemented

### Code Quality
- **PEP 8 Compliance** - Python coding standards followed
- **Type Hints** - Enhanced code readability and IDE support
- **Docstrings** - Comprehensive documentation for all methods
- **Error Handling** - Robust exception handling throughout

### Test Design
- **Independent Tests** - Each test can run independently
- **Data-driven Approach** - Parameterized tests for flexibility
- **Reusable Components** - Common functionality in base classes
- **Clear Assertions** - Meaningful assertion messages

### Maintenance
- **Modular Design** - Easy to extend and modify
- **Configuration Management** - Centralized configuration
- **Logging Strategy** - Comprehensive logging for debugging
- **Version Control** - Git-friendly structure

## 🐛 Troubleshooting

### Common Issues and Solutions

1. **ChromeDriver Issues**
   ```bash
   # Update Chrome browser to latest version
   # Selenium manager will handle driver compatibility
   ```

2. **Element Not Found Errors**
   ```bash
   # Check if page is fully loaded
   # Verify element locators are correct
   # Increase wait timeouts if needed
   ```

3. **Test Failures Due to Timing**
   ```bash
   # Adjust wait times in base_page.py
   # Use explicit waits instead of implicit waits
   ```

4. **Permission Issues**
   ```bash
   # Run terminal as administrator (Windows)
   # Check file permissions for screenshot directory
   ```

## 📈 Future Enhancements

### Planned Features
- **Cross-browser Testing** - Firefox, Safari, Edge support
- **Mobile Testing** - Responsive design validation
- **API Testing Integration** - Backend API validation
- **Performance Testing** - Load time and response validation
- **CI/CD Integration** - GitHub Actions, Jenkins pipeline
- **Database Validation** - Order data persistence testing

### Scalability Improvements
- **Docker Integration** - Containerized test execution
- **Cloud Testing** - Selenium Grid, BrowserStack integration
- **Test Data Management** - External test data sources
- **Advanced Reporting** - Custom dashboards and metrics

## 🤝 Contributing

### Development Guidelines
1. Follow existing code structure and naming conventions
2. Add comprehensive tests for new features
3. Update documentation for any changes
4. Ensure all tests pass before submitting changes
5. Use meaningful commit messages

### Code Review Process
1. Create feature branch from main
2. Implement changes with tests
3. Submit pull request with description
4. Address review feedback
5. Merge after approval

## 📄 License

This project is created for educational and demonstration purposes. Feel free to use and modify according to your needs.

## 📞 Support

For questions, issues, or contributions:
- Create an issue in the repository
- Review existing documentation
- Check troubleshooting section
- Follow best practices guide

---

**Project Status**: ✅ Complete and Production Ready

**Last Updated**: August 2025

**Test Coverage**: 10/10 Test Cases Implemented

**Framework Maturity**: Production-grade with comprehensive error handling and reporting