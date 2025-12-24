# Consultation Module

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Create `.env` file with database credentials
3. Run: `mysql -u root -p < schema.sql`
4. Run: `python app.py`

## Features

- Add diagnosis (staff)
- View consultation history (patients)
- Prescription and notes support

## Files

- `app.py` - Flask application
- `models.py` - User, Appointment, Consultation models
- `routes.py` - Consultation routes
- `templates/add_consultation.html` - Add consultation form
- `templates/patient_consultations.html` - Patient view
- `schema.sql` - Consultations table

