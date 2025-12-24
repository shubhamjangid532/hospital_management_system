# Hospital Management System

A comprehensive Flask-based hospital management system with role-based access control (RBAC) for managing hospitals, staff, patients, appointments, consultations, and lab tests.

## Features

- **Authentication & Authorization**: Secure login/registration with role-based access control
- **Admin Dashboard**: Manage hospitals, staff, and assignments
- **Patient Portal**: Book appointments, view consultations, and access lab reports
- **Staff Dashboard**: Manage appointments, add consultations, and update lab tests
- **Role-Based Access**: Admin, Staff, and Patient roles with appropriate permissions

## Tech Stack

- **Backend**: Flask 3.0.0
- **Database**: MySQL (via PyMySQL)
- **Authentication**: Flask-Login
- **Testing**: pytest, Playwright
- **Frontend**: HTML, CSS, JavaScript

## Setup

### Prerequisites

- Python 3.9+
- MySQL Server
- Virtual environment (recommended)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd hospital_management_system
```

2. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install Playwright browsers (for E2E tests):
```bash
playwright install
```

5. Configure database:
   - Create a MySQL database named `hospital_db` (or configure in `.env`)
   - Update database credentials in `config.py` or set environment variables

6. Run the application:
```bash
python app.py
```

The application will run on `http://localhost:5001`

## Testing

The project includes comprehensive test suites using pytest and Playwright.

### Quick Start

Run all tests:
```bash
./run_tests.sh
```

Or using pytest directly:
```bash
pytest
```

### Test Categories

- **Unit/Integration Tests**: Located in `tests/` directory
  - `test_auth.py`: Authentication tests
  - `test_admin.py`: Admin route tests
  - `test_patient.py`: Patient route tests
  - `test_staff.py`: Staff route tests
  - `test_health.py`: Health check tests

- **E2E Tests**: Located in `tests/e2e/` directory
  - `test_playwright_auth.py`: Authentication workflows
  - `test_playwright_admin.py`: Admin workflows
  - `test_playwright_patient.py`: Patient workflows

### Running Specific Tests

```bash
# Run only unit tests
./run_tests.sh unit

# Run only E2E tests
./run_tests.sh e2e

# Run specific module tests
./run_tests.sh auth
./run_tests.sh admin
./run_tests.sh patient
./run_tests.sh staff

# Run with coverage
./run_tests.sh coverage
```

### Using pytest directly:

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_auth.py

# Run with coverage
pytest --cov=. --cov-report=html

# Run with markers
pytest -m auth
pytest -m admin
pytest -m "not e2e"  # Exclude E2E tests
```

For more details, see [tests/README.md](tests/README.md)

## Project Structure

```
hospital_management_system/
├── app.py                  # Main application file
├── config.py               # Configuration settings
├── extensions.py           # Flask extensions
├── requirements.txt        # Python dependencies
├── pytest.ini             # Pytest configuration
├── run_tests.sh           # Test runner script
├── models/                 # Database models
│   ├── user.py
│   ├── hospital.py
│   ├── appointment.py
│   ├── consultation.py
│   ├── lab.py
│   └── staff_assignment.py
├── routes/                 # Route blueprints
│   ├── auth.py
│   ├── admin.py
│   ├── patient.py
│   └── staff.py
├── templates/              # HTML templates
│   ├── base.html
│   ├── auth/
│   ├── admin/
│   ├── patient/
│   └── staff/
├── static/                 # Static files (CSS, JS)
│   └── css/
├── utils/                  # Utility functions
│   ├── permissions.py
│   └── validators.py
└── tests/                  # Test suites
    ├── conftest.py
    ├── test_auth.py
    ├── test_admin.py
    ├── test_patient.py
    ├── test_staff.py
    ├── test_health.py
    └── e2e/                # E2E tests
        ├── test_playwright_auth.py
        ├── test_playwright_admin.py
        └── test_playwright_patient.py
```

## Environment Variables

Create a `.env` file (optional) with:

```env
SECRET_KEY=your-secret-key-here
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your-password
MYSQL_DATABASE=hospital_db
MYSQL_TEST_DATABASE=hospital_db_test
```

## API Endpoints

### Authentication
- `GET/POST /register` - User registration
- `GET/POST /login` - User login
- `GET /logout` - User logout

### Admin Routes
- `GET /admin/dashboard` - Admin dashboard
- `GET/POST /admin/hospital/create` - Create hospital
- `GET/POST /admin/staff/create` - Create staff member
- `GET/POST /admin/staff/assign` - Assign staff to hospital

### Patient Routes
- `GET /patient/dashboard` - Patient dashboard
- `GET /patient/appointments` - View appointments
- `GET/POST /patient/appointment/book` - Book appointment
- `GET /patient/consultations` - View consultations
- `GET /patient/lab_reports` - View lab reports

### Staff Routes
- `GET /staff/dashboard` - Staff dashboard
- `GET /staff/appointments` - View appointments
- `GET/POST /staff/appointment/<id>/consultation` - Add consultation
- `GET/POST /staff/lab/<id>/update` - Update lab test

### Health Check
- `GET /health` - Application health status

## Contributing

1. Write tests for new features
2. Ensure all tests pass: `pytest`
3. Follow PEP 8 style guidelines
4. Update documentation as needed

## License

[Add your license here]

