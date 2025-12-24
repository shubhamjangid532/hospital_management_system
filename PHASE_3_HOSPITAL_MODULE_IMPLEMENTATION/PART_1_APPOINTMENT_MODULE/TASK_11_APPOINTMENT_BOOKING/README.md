# Appointment Module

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

5. Test:
- Login as patient: Book appointments
- Login as staff: View and update appointment status

## Features

- Book appointment (patients)
- View appointments (patients and staff)
- Update appointment status (staff/admin)
- Status: scheduled, completed, cancelled

## Files

- `app.py` - Flask application
- `models.py` - User, Hospital, Appointment models
- `routes.py` - Appointment routes
- `templates/book_appointment.html` - Book appointment form
- `templates/patient_appointments.html` - Patient view
- `templates/staff_appointments.html` - Staff view with status update
- `schema.sql` - Appointments table

