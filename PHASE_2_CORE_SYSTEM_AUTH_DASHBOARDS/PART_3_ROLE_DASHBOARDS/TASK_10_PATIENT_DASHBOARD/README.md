# Patient Dashboard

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

5. Login as patient:
- Visit http://localhost:5000/login
- Use patient credentials

## Features

- Patient login (patient/admin role only)
- Book appointments
- View appointment history
- View consultation reports
- View lab test reports

## Files

- `app.py` - Flask application
- `models.py` - User, Hospital, Appointment, Consultation, LabTest models
- `routes.py` - Patient routes
- `decorators.py` - Patient role decorator
- `templates/patient_dashboard.html` - Main dashboard
- `templates/book_appointment.html` - Book appointment form
- `templates/appointments.html` - Appointments list
- `templates/consultations.html` - Consultation reports
- `templates/lab_reports.html` - Lab reports
- `schema.sql` - Appointments, consultations, lab_tests tables
