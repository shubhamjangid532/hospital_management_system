# Testing Guide

This directory contains comprehensive test suites for the Hospital Management System using pytest and Playwright.

## Test Structure

```
tests/
├── __init__.py
├── conftest.py              # Pytest fixtures and configuration
├── test_auth.py             # Authentication tests (login, register, logout)
├── test_admin.py            # Admin route tests
├── test_patient.py          # Patient route tests
├── test_staff.py            # Staff route tests
├── test_health.py           # Health check endpoint tests
└── e2e/                     # End-to-end tests with Playwright
    ├── __init__.py
    ├── test_playwright_auth.py
    ├── test_playwright_admin.py
    └── test_playwright_patient.py
```

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Install Playwright browsers:
```bash
playwright install
```

## Running Tests

### Run all pytest tests:
```bash
pytest
```

### Run specific test file:
```bash
pytest tests/test_auth.py
```

### Run with coverage:
```bash
pytest --cov=. --cov-report=html
```

### Run only unit tests:
```bash
pytest -m "not e2e"
```

### Run only E2E tests:
```bash
pytest tests/e2e/ -v
```

### Run tests with specific markers:
```bash
pytest -m auth          # Authentication tests
pytest -m admin          # Admin tests
pytest -m patient        # Patient tests
pytest -m staff          # Staff tests
```

## Test Configuration

- `pytest.ini`: Main pytest configuration
- `conftest.py`: Shared fixtures and test setup
- `playwright.config.py`: Playwright configuration

## Test Database

Tests use a separate test database (`hospital_db_test`) to avoid affecting production data. Make sure your MySQL server is running and accessible.

## Writing New Tests

1. **Unit/Integration Tests**: Add to appropriate test file in `tests/` directory
2. **E2E Tests**: Add to `tests/e2e/` directory using Playwright
3. **Fixtures**: Add shared fixtures to `conftest.py`

## Test Coverage

The test suite covers:
- ✅ Authentication (login, register, logout)
- ✅ Authorization (role-based access control)
- ✅ Admin routes (dashboard, create hospital, create staff)
- ✅ Patient routes (dashboard, appointments, booking)
- ✅ Staff routes (dashboard, appointments, consultations)
- ✅ Health check endpoint
- ✅ E2E user workflows

