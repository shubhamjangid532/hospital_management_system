"""
Playwright E2E tests for admin workflows.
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


class TestAdminE2E:
    """End-to-end tests for admin workflows using Playwright."""
    
    def test_admin_dashboard_requires_login(self, page: Page, base_url):
        """Test that admin dashboard requires login."""
        page.goto(f"{base_url}/admin/dashboard")
        
        # Should redirect to login
        expect(page).to_have_url(containing="/login", timeout=5000)
    
    def test_create_hospital_requires_login(self, page: Page, base_url):
        """Test that create hospital page requires login."""
        page.goto(f"{base_url}/admin/hospital/create")
        
        # Should redirect to login
        expect(page).to_have_url(containing="/login", timeout=5000)
    
    def test_create_staff_requires_login(self, page: Page, base_url):
        """Test that create staff page requires login."""
        page.goto(f"{base_url}/admin/staff/create")
        
        # Should redirect to login
        expect(page).to_have_url(containing="/login", timeout=5000)
    
    def test_admin_workflow_after_login(self, page: Page, base_url):
        """Test admin workflow after successful login."""
        # This would require:
        # 1. Login as admin
        # 2. Navigate to dashboard
        # 3. Create hospital
        # 4. Create staff
        # 5. Assign staff to hospital
        
        # For now, just verify pages exist
        page.goto(base_url)
        expect(page.locator("text=Hospital Management System")).to_be_visible()

