# Admin Dashboard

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

5. Login as admin:
- Visit http://localhost:5000/login
- Use admin credentials (create admin user first in database or via registration)

## Features

- Admin login (admin role only)
- Create hospitals
- Create staff members
- Assign staff to hospitals with modules (appointment, consultation, lab)
- View hospitals and staff assignments

## Files

- `app.py` - Flask application
- `models.py` - User, Hospital, StaffAssignment models
- `routes.py` - Admin routes
- `decorators.py` - Admin role decorator
- `templates/admin_dashboard.html` - Main dashboard
- `templates/create_hospital.html` - Hospital creation
- `templates/create_staff.html` - Staff creation
- `templates/assign_staff.html` - Staff assignment
- `schema.sql` - Hospitals and staff_assignments tables
