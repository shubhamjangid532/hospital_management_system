"""
Playwright configuration for E2E tests.
"""
from playwright.sync_api import Playwright, sync_playwright
import pytest


@pytest.fixture(scope="session")
def playwright():
    """Playwright instance for the test session."""
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright):
    """Browser instance for the test session."""
    browser = playwright.chromium.launch(headless=True)
    yield browser
    browser.close()


@pytest.fixture
def page(browser):
    """Page instance for each test."""
    page = browser.new_page()
    yield page
    page.close()

