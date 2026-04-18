# QA UI Automation Project

This project is a simple UI test automation framework built with Python, Selenium, and Pytest.

## Project Scope

The following test scenarios are automated on SauceDemo:

- Successful login
- Invalid login
- Add product to cart
- Logout

## Technologies Used

- Python
- Selenium
- Pytest

## Project Structure

qa-ui-project/
- pages/
- tests/
- conftest.py
- requirements.txt
- README.md

## Installation

1. Clone the repository
2. Create a virtual environment
3. Install dependencies

```bash
pip install -r requirements.txt

Run Tests
pytest -v
Notes

This project uses the Page Object Model (POM) design pattern to keep the code maintainable and reusable.