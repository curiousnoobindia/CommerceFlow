<img width="1916" height="1017" alt="image" src="https://github.com/user-attachments/assets/8e47934d-c8ff-429f-8f5f-2a410ae5c1c6" /># CommerceFlow

UI test automation for [SauceDemo](https://www.saucedemo.com/), a demo e-commerce site, built with Python, Playwright and Pytest using the Page Object Model.

**Status:** in progress.

## What is tested

| Area | Check |
|---|---|
| Login | A valid user reaches the inventory page |
| Login | A wrong password shows an error |
| Login | Empty credentials show an error |
| Inventory | The product list is visible |
| Inventory | Six products are listed |
| Inventory | Six "Add to cart" buttons are visible |
| Inventory | The Sauce Labs Backpack is priced at $29.99 |

## Tech stack

- Python 3.14
- Playwright (sync API)
- Pytest with pytest-playwright

## Project structure

```text
CommerceFlow/
├── pages/          # Page objects: locators and page actions
├── tests/          # Test scenarios and assertions
├── pytest.ini
└── requirements.txt
```

## Setup

```bash
git clone https://github.com/curiousnoobindia/CommerceFlow.git
cd CommerceFlow
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
```

## Run the tests

```bash
pytest                  # all tests
pytest --headed         # watch them in a browser
pytest -k backpack      # only tests matching a name
```

The tests run against the live SauceDemo site, so you need an internet connection.

## Planned

- Data validation for all six products
- Product sorting
- Cart and checkout flows
- GitHub Actions to run tests on every push
