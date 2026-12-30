import pytest
from playwright.sync_api import Page, expect

@pytest.mark.parametrize("url, expected_title", [ ("https://playwright.dev/", "Fast and reliable end-to-end testing"),
    ("https://www.python.org/", "Welcome to Python.org")])

def test_validate_page_title(page: Page, url, expected_title):
      page.goto(url)
      expect(page).to_have_title()