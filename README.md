# CommerceFlow

### E-commerce UI Test Automation Framework

CommerceFlow is a UI test automation project built with **Python, Playwright, and Pytest**. It automates key e-commerce workflows on [SauceDemo](https://www.saucedemo.com/), covering authentication, product inventory, sorting, shopping cart operations, and checkout functionality.

The project follows the **Page Object Model (POM)** design pattern to separate page interactions from test logic and build a maintainable automation framework.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Playwright | Browser automation |
| Pytest | Test execution and test management |
| pytest-playwright | Playwright integration with Pytest |
| Page Object Model | Framework design pattern |
| Git & GitHub | Version control |

## Project Structure

```text
CommerceFlow/
│
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

### Directory Overview

- `pages/` — Page Object classes containing page locators and reusable interactions.
- `tests/` — Test cases validating application functionality.
- `conftest.py` — Shared Pytest fixtures.
- `pytest.ini` — Pytest configuration.
- `requirements.txt` — Project dependencies.

## Test Coverage

### 1. Authentication

- Valid user login.
- Invalid password validation.
- Empty credential validation.
- Login error message verification.

### 2. Inventory Management

- Inventory page visibility.
- Product count validation.
- Add-to-cart button visibility.
- Product name, description, and price validation.
- Product details verification across all six available products.

### 3. Product Sorting

- Sort products alphabetically (A–Z).
- Sort products alphabetically (Z–A).
- Sort products by price (low to high).
- Sort products by price (high to low).
- Verify selected sorting options and resulting product order.

### 4. Shopping Cart

- Cart page visibility.
- Add a single product to the cart.
- Add multiple products to the cart.
- Remove products from the cart.
- Validate cart badge updates.
- Verify product button state changes after adding products.

### 5. Checkout

- Checkout information form visibility.
- Customer information input validation.
- Empty form submission validation.
- First name, last name, and postal code validation.
- Checkout navigation button visibility.
- Order overview visibility.
- Product count and product details verification.
- Order completion confirmation.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/curiousnoobindia/CommerceFlow.git
cd CommerceFlow
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Linux / macOS**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright browser

```bash
playwright install chromium
```

On Linux, install the required system dependencies if needed:

```bash
playwright install-deps
```

## Running Tests

Run the complete test suite:

```bash
pytest
```

Run tests with detailed output:

```bash
pytest -v
```

Run tests with standard output enabled:

```bash
pytest -v -s
```

Run a specific test module:

```bash
pytest tests/test_login.py -v
pytest tests/test_inventory.py -v
pytest tests/test_cart.py -v
pytest tests/test_checkout.py -v
```

Run tests with a visible browser:

```bash
pytest --headed
```

## Application Under Test

**SauceDemo:** https://www.saucedemo.com/

CommerceFlow uses the publicly available SauceDemo application as its test environment.

An active internet connection is required to execute the tests.

## Project Status

**Currently in development.**

The project covers authentication, inventory management, product sorting, shopping cart operations, and checkout testing.

---

## Author

**Shubham Bhange**

GitHub: [curiousnoobindia](https://github.com/curiousnoobindia)

Repository: [CommerceFlow](https://github.com/curiousnoobindia/CommerceFlow)