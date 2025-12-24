# Staff Dashboard

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create `.env` file:
```
SECRET_KEY=your-secret-key
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your-password
MYSQL_DATABASE=hospital_db
```

3. Create database tables:
```bash
mysql -u root -p < schema.sql
```

4. Run application:
```bash
python app.py
```

5. Login as staff:
- Visit http://localhost:5000/login
- Use staff credentials

## Features

- Staff login (staff/admin role only)
- View assigned hospitals and modules
- View appointments assigned to staff
- Add consultations for appointments
- Create and update lab test results

## Files

- `app.py` - Flask application
- `models.py` - User, StaffAssignment, Appointment, Consultation, LabTest models
- `routes.py` - Staff routes
- `decorators.py` - Staff role decorator
- `templates/staff_dashboard.html` - Main dashboard
- `templates/appointments.html` - Appointments list
- `templates/add_consultation.html` - Add consultation form
- `templates/update_lab.html` - Lab test management
- `schema.sql` - Appointments, consultations, lab_tests tables
