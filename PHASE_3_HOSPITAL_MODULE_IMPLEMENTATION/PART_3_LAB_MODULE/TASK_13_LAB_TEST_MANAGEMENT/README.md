# Lab Module

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Create `.env` file with database credentials
3. Run: `mysql -u root -p < schema.sql`
4. Run: `python app.py`

## Features

- Lab request (staff)
- Result update (staff)
- Report view (patients)

## Files

- `app.py` - Flask application
- `models.py` - User, Appointment, LabTest models
- `routes.py` - Lab routes
- `templates/manage_lab.html` - Lab test management
- `templates/patient_lab_reports.html` - Patient view
- `schema.sql` - Lab_tests table

