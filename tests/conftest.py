"""
Pytest configuration and fixtures for testing the Hospital Management System.
"""
import os
import sys
import pytest
from flask import Flask
import pymysql

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import app and config
import app as app_module
from config import Config


class TestConfig(Config):
    """Test configuration that uses a separate test database."""
    TESTING = True
    MYSQL_DATABASE = os.environ.get('MYSQL_TEST_DATABASE') or 'hospital_db_test'
    SECRET_KEY = 'test-secret-key'
    WTF_CSRF_ENABLED = False


@pytest.fixture(scope='session')
def app():
    """Create and configure a test Flask application."""
    flask_app = app_module.app
    flask_app.config.from_object(TestConfig)
    flask_app.config['TESTING'] = True
    
    # Create test database if it doesn't exist
    try:
        conn = pymysql.connect(
            host=TestConfig.MYSQL_HOST,
            port=TestConfig.MYSQL_PORT,
            user=TestConfig.MYSQL_USER,
            password=TestConfig.MYSQL_PASSWORD
        )
        with conn.cursor() as cursor:
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {TestConfig.MYSQL_DATABASE}")
        conn.close()
    except Exception:
        pass  # Database might not be available in CI
    
    yield flask_app


@pytest.fixture
def client(app):
    """Create a test client for the Flask application."""
    return app.test_client()


@pytest.fixture
def runner(app):
    """Create a test CLI runner for the Flask application."""
    return app.test_cli_runner()


@pytest.fixture
def auth_headers(client):
    """Helper fixture to get authentication headers after login."""
    def _login(username, password):
        response = client.post('/login', data={
            'username': username,
            'password': password
        }, follow_redirects=True)
        return response
    
    return _login


@pytest.fixture
def test_user_data():
    """Sample user data for testing."""
    return {
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'Test123!@#',
        'role': 'patient'
    }


@pytest.fixture
def test_admin_data():
    """Sample admin user data for testing."""
    return {
        'username': 'admin',
        'email': 'admin@example.com',
        'password': 'Admin123!@#',
        'role': 'admin'
    }


@pytest.fixture
def test_staff_data():
    """Sample staff user data for testing."""
    return {
        'username': 'staff',
        'email': 'staff@example.com',
        'password': 'Staff123!@#',
        'role': 'staff'
    }


@pytest.fixture
def authenticated_patient(client, test_user_data):
    """Create and login a test patient user."""
    from models.user import User
    import pymysql
    
    # Try to create user (might fail if exists or DB unavailable)
    try:
        User.create(
            test_user_data['username'],
            test_user_data['email'],
            test_user_data['password'],
            test_user_data['role']
        )
    except (pymysql.Error, Exception):
        pass  # User might already exist or DB unavailable
    
    # Login
    try:
        client.post('/login', data={
            'username': test_user_data['username'],
            'password': test_user_data['password']
        }, follow_redirects=True)
    except Exception:
        pass  # Skip if DB unavailable
    
    return test_user_data


@pytest.fixture
def authenticated_admin(client, test_admin_data):
    """Create and login a test admin user."""
    from models.user import User
    import pymysql
    
    try:
        User.create(
            test_admin_data['username'],
            test_admin_data['email'],
            test_admin_data['password'],
            test_admin_data['role']
        )
    except (pymysql.Error, Exception):
        pass  # User might already exist or DB unavailable
    
    try:
        client.post('/login', data={
            'username': test_admin_data['username'],
            'password': test_admin_data['password']
        }, follow_redirects=True)
    except Exception:
        pass  # Skip if DB unavailable
    
    return test_admin_data


@pytest.fixture
def authenticated_staff(client, test_staff_data):
    """Create and login a test staff user."""
    from models.user import User
    import pymysql
    
    try:
        User.create(
            test_staff_data['username'],
            test_staff_data['email'],
            test_staff_data['password'],
            test_staff_data['role']
        )
    except (pymysql.Error, Exception):
        pass  # User might already exist or DB unavailable
    
    try:
        client.post('/login', data={
            'username': test_staff_data['username'],
            'password': test_staff_data['password']
        }, follow_redirects=True)
    except Exception:
        pass  # Skip if DB unavailable
    
    return test_staff_data

