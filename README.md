# CommerceFlow

**E-commerce UI Test Automation Framework**

CommerceFlow is a Python-based UI test automation framework built using **Playwright and Pytest**, following the **Page Object Model (POM)** design pattern.

The project focuses on automating and validating essential e-commerce workflows, including user authentication, inventory management, product sorting, and shopping cart operations.

The objective is to build a maintainable, reusable, and scalable automation framework that follows industry-standard testing practices.

## Tech Stack

- **Language:** Python
- **Automation:** Playwright
- **Test Framework:** Pytest
- **Design Pattern:** Page Object Model (POM)
- **Version Control:** Git and GitHub
- **IDE:** Visual Studio Code

## Application Under Test

[SauceDemo](https://www.saucedemo.com/)

CommerceFlow uses SauceDemo as its application under test.

## Project Structure

```text
CommerceFlow/
│
├── pages/
│   ├── login_page.py
│   └── inventory_page.py
│
├── tests/
│   ├── test_login.py
│   └── test_inventory.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Implemented Features

### 1. Authentication Testing
- Valid user login.
- Invalid password validation.
- Empty credentials validation.
- Login error message verification.

### 2. Inventory Testing
- Inventory page visibility verification.
- Product count validation.
- Product information verification.
- Product price verification.
- Add-to-cart button visibility verification.

### 3. Product Sorting
- Alphabetical sorting (A–Z).
- Reverse alphabetical sorting (Z–A).
- Price sorting (Low to High).
- Price sorting (High to Low).
- Actual UI order validation against expected sorting order.

## Test Architecture

The framework follows the Page Object Model design pattern.

- **Pages:** Contains page classes, locators, and reusable page interaction and verification methods.
- **Tests:** Contains test cases that validate application behaviour.
- **conftest.py:** Contains shared Pytest fixtures and test setup.
- **pytest.ini:** Contains Pytest configuration.

## Installation and Setup

### Prerequisites

- Python 3.x
- Git
- Playwright
- Pytest

### 1. Clone the repository

```bash
git clone https://github.com/curiousnoobindia/CommerceFlow.git
```

### 2. Navigate to the project directory

```bash
cd CommerceFlow
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Linux / Kali Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Playwright browsers

```bash
playwright install
```

On Linux, you may also need:

```bash
playwright install-deps
```

## Running Tests

Run the complete test suite:

```bash
pytest
```

Run tests with console output:

```bash
pytest -v -s
```

Run a specific test module:

```bash
pytest tests/test_login.py -v
```

```bash
pytest tests/test_inventory.py -v
```

## Planned Features

The following features are planned for future development:

- Shopping cart functionality.
- Add and remove product validation.
- Cart item count verification.
- Cart product details validation.
- Checkout workflow automation.
- End-to-end purchase scenarios.
- GitHub Actions integration for Continuous Integration (CI).
- Test reporting and execution improvements.

## Project Goals

CommerceFlow is being developed to demonstrate practical skills in:

- Python programming.
- Web UI automation using Playwright.
- Pytest test design and execution.
- Page Object Model architecture.
- Test assertions and validation.
- Reusable test components and fixtures.
- Git version control.
- Continuous Integration.

---

**Project Status:** Under Development

**Repository:** [GitHub - CommerceFlow](https://github.com/curiousnoobindia/CommerceFlow)