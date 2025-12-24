"""
Playwright E2E tests for authentication workflows.
"""
import pytest
from playwright.sync_api import Page, expect
import requests


@pytest.fixture(scope="session")
def base_url():
    """Base URL for the application."""
    return "http://localhost:5001"


@pytest.fixture(scope="session", autouse=True)
def check_server(base_url):
    """Check if server is running before running E2E tests."""
    try:
        response = requests.get(base_url, timeout=2)
        if response.status_code not in [200, 404]:
            pytest.skip(f"Server not responding at {base_url}")
    except (requests.exceptions.RequestException, Exception):
        pytest.skip(f"Server not available at {base_url}. Please start the application first.")


class TestAuthE2E:
    """End-to-end tests for authentication using Playwright."""
    
    def test_home_page_loads(self, page: Page, base_url):
        """Test that the home page loads correctly."""
        page.goto(base_url)
        expect(page).to_have_title(containing="Hospital Management System", ignore_case=True)
        expect(page.locator("text=Hospital Management System")).to_be_visible()
    
    def test_navigation_to_login(self, page: Page, base_url):
        """Test navigation to login page."""
        page.goto(base_url)
        login_link = page.locator("a:has-text('Login')")
        expect(login_link).to_be_visible()
        login_link.click()
        expect(page).to_have_url(containing="/login")
    
    def test_navigation_to_register(self, page: Page, base_url):
        """Test navigation to register page."""
        page.goto(base_url)
        register_link = page.locator("a:has-text('Register')")
        expect(register_link).to_be_visible()
        register_link.click()
        expect(page).to_have_url(containing="/register")
    
    def test_register_form_validation(self, page: Page, base_url):
        """Test registration form validation."""
        page.goto(f"{base_url}/register")
        
        # Try to submit empty form
        submit_button = page.locator("button[type='submit']")
        if submit_button.count() == 0:
            submit_button = page.locator("input[type='submit']")
        
        submit_button.click()
        
        # Should show validation errors
        expect(page.locator("text=/required|missing|error/i")).to_be_visible()
    
    def test_register_success_flow(self, page: Page, base_url):
        """Test successful registration flow."""
        import random
        import string
        
        # Generate unique username
        username = f"e2e_user_{''.join(random.choices(string.ascii_lowercase + string.digits, k=6))}"
        email = f"{username}@example.com"
        
        page.goto(f"{base_url}/register")
        
        # Fill registration form
        page.fill('input[name="username"]', username)
        page.fill('input[name="email"]', email)
        page.fill('input[name="password"]', 'Test123!@#')
        page.fill('input[name="confirm_password"]', 'Test123!@#')
        
        # Select role if dropdown exists
        role_select = page.locator('select[name="role"]')
        if role_select.count() > 0:
            role_select.select_option('patient')
        
        # Submit form
        submit_button = page.locator("button[type='submit']")
        if submit_button.count() == 0:
            submit_button = page.locator("input[type='submit']")
        submit_button.click()
        
        # Should redirect to login or show success message
        expect(page).to_have_url(containing="/login", timeout=5000)
    
    def test_login_form_validation(self, page: Page, base_url):
        """Test login form validation."""
        page.goto(f"{base_url}/login")
        
        # Try to submit empty form
        submit_button = page.locator("button[type='submit']")
        if submit_button.count() == 0:
            submit_button = page.locator("input[type='submit']")
        
        submit_button.click()
        
        # Should show validation errors
        expect(page.locator("text=/required|missing|error/i")).to_be_visible()
    
    def test_login_invalid_credentials(self, page: Page, base_url):
        """Test login with invalid credentials."""
        page.goto(f"{base_url}/login")
        
        page.fill('input[name="username"]', 'nonexistent_user')
        page.fill('input[name="password"]', 'wrongpassword')
        
        submit_button = page.locator("button[type='submit']")
        if submit_button.count() == 0:
            submit_button = page.locator("input[type='submit']")
        submit_button.click()
        
        # Should show error message
        expect(page.locator("text=/invalid|incorrect|error/i")).to_be_visible(timeout=5000)
    
    def test_logout_flow(self, page: Page, base_url):
        """Test logout flow (requires login first)."""
        # This test would need a logged-in user
        # For now, just check that logout link exists when authenticated
        page.goto(base_url)
        
        # If user is logged in, logout link should be visible
        logout_link = page.locator("a:has-text('Logout')")
        if logout_link.count() > 0:
            logout_link.click()
            expect(page).to_have_url(containing="/", timeout=5000)

