# CommerceFlow

**E-commerce UI Test Automation Framework**

CommerceFlow is a Python UI test automation framework built with **Playwright and Pytest**, following the **Page Object Model (POM)** design pattern. It tests login, inventory, sorting, cart and checkout on [SauceDemo](https://www.saucedemo.com/), with the aim of keeping tests maintainable and reusable.

## Tech Stack

- **Language:** Python
- **Automation:** Playwright (sync API)
- **Test Framework:** Pytest with pytest-playwright
- **Design Pattern:** Page Object Model

## Project Structure

```text
CommerceFlow/
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   └── test_checkout.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

- **pages/** holds locators and reusable page actions.
- **tests/** holds the test scenarios.
- **conftest.py** holds shared fixtures, such as login.

## Test Coverage

### Authentication
- Valid login
- Error messages for a wrong password and empty credentials

### Inventory
- Product list, product count and "Add to cart" buttons
- Name, description and price of all six products

### Product Sorting
- Name: A–Z and Z–A
- Price: low to high and high to low

### Shopping Cart
- Cart page loads
- Adding one or more products
- Removing products

### Checkout
- Customer information form and buttons
- Submitting with missing details
- Products shown on the order overview
- Order completion

## Setup

```bash
git clone https://github.com/curiousnoobindia/CommerceFlow.git
cd CommerceFlow
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
```

On Linux, you may also need `playwright install-deps`.

## Running Tests

```bash
pytest                              # all tests
pytest -v -s                        # detailed output
pytest tests/test_login.py -v       # one module
pytest --headed                     # watch in a browser
```

The tests need an internet connection because they run against the live site.

## Planned

- End-to-end purchase through the UI
- Order total and tax validation
- GitHub Actions for continuous integration
- Test reports, screenshots and traces

**Project status:** under development