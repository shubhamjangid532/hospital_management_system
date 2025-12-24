#!/bin/bash

# Test runner script for Hospital Management System

echo "========================================="
echo "Hospital Management System - Test Runner"
echo "========================================="
echo ""

# Check if virtual environment is activated
if [ -z "$VIRTUAL_ENV" ]; then
    echo "⚠️  Virtual environment not activated. Activating..."
    source venv/bin/activate
fi

# Install/update dependencies
echo "📦 Installing/updating dependencies..."
pip install -q -r requirements.txt

# Install Playwright browsers if not already installed
echo "🌐 Checking Playwright browsers..."
playwright install --with-deps chromium 2>/dev/null || echo "Playwright browsers already installed or installation skipped"

echo ""
echo "🧪 Running pytest tests..."
echo ""

# Run tests based on argument
case "$1" in
    unit)
        echo "Running unit tests only..."
        pytest tests/ -v -m "not e2e"
        ;;
    e2e)
        echo "Running E2E tests only..."
        pytest tests/e2e/ -v
        ;;
    auth)
        echo "Running authentication tests..."
        pytest tests/test_auth.py -v
        ;;
    admin)
        echo "Running admin tests..."
        pytest tests/test_admin.py -v
        ;;
    patient)
        echo "Running patient tests..."
        pytest tests/test_patient.py -v
        ;;
    staff)
        echo "Running staff tests..."
        pytest tests/test_staff.py -v
        ;;
    coverage)
        echo "Running tests with coverage..."
        pytest --cov=. --cov-report=html --cov-report=term-missing
        echo "Coverage report generated in htmlcov/"
        ;;
    *)
        echo "Running all tests..."
        pytest tests/ -v
        ;;
esac

echo ""
echo "✅ Tests completed!"

