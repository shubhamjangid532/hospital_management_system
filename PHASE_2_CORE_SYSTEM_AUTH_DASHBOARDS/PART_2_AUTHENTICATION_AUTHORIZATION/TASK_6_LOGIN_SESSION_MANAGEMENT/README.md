# Login & Session Management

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

3. Create database and users table:
```bash
mysql -u root -p < schema.sql
```

4. Run application:
```bash
python app.py
```

5. Visit:
- http://localhost:5000
- http://localhost:5000/register
- http://localhost:5000/login

## Features

- User registration
- Login/Logout
- Password hashing
- Session management with Flask-Login

## Files

- `app.py` - Flask application with login manager
- `models.py` - User model
- `routes.py` - Authentication routes
- `templates/login.html` - Login page
- `templates/register.html` - Registration page
- `schema.sql` - Users table
