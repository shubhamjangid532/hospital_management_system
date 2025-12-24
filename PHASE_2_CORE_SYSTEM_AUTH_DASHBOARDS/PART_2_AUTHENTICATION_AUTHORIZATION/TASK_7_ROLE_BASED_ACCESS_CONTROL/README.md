# Role-Based Access Control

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

3. Database should already have users table from TASK_6:
```bash
mysql -u root -p < schema.sql
```

4. Run application:
```bash
python app.py
```

5. Test access:
- Register users with different roles (admin, staff, patient)
- Login and try accessing role-specific dashboards
- Try accessing /admin/dashboard as staff/patient (should get 403)

## Features

- Role decorators: `@admin_required`, `@staff_required`, `@patient_required`
- Protected routes based on user roles
- 403 error page for unauthorized access
- Role-specific dashboards

## Files

- `app.py` - Flask application with RBAC
- `models.py` - User model
- `routes.py` - Authentication and protected routes
- `decorators.py` - Role-based decorators
- `templates/admin_dashboard.html` - Admin only
- `templates/staff_dashboard.html` - Staff and Admin
- `templates/patient_dashboard.html` - Patient and Admin
- `templates/403.html` - Access denied page
