"""
Playwright E2E tests for patient workflows.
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


class TestPatientE2E:
    """End-to-end tests for patient workflows using Playwright."""
    
    def test_patient_dashboard_access_requires_login(self, page: Page, base_url):
        """Test that patient dashboard requires login."""
        page.goto(f"{base_url}/patient/dashboard")
        
        # Should redirect to login or show error
        expect(page).to_have_url(containing="/login", timeout=5000)
    
    def test_patient_appointments_page_requires_login(self, page: Page, base_url):
        """Test that appointments page requires login."""
        page.goto(f"{base_url}/patient/appointments")
        
        # Should redirect to login
        expect(page).to_have_url(containing="/login", timeout=5000)
    
    def test_book_appointment_page_requires_login(self, page: Page, base_url):
        """Test that book appointment page requires login."""
        page.goto(f"{base_url}/patient/appointment/book")
        
        # Should redirect to login
        expect(page).to_have_url(containing="/login", timeout=5000)
    
    def test_patient_workflow_after_login(self, page: Page, base_url):
        """Test patient workflow after successful login."""
        # This would require:
        # 1. Register/login as patient
        # 2. Navigate to dashboard
        # 3. Check dashboard content
        # 4. Navigate to book appointment
        # 5. Fill appointment form
        
        # For now, just verify pages exist
        page.goto(base_url)
        expect(page.locator("text=Hospital Management System")).to_be_visible()

