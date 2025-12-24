# Application Setup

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

3. Create database:
```bash
mysql -u root -p < schema.sql
```

4. Run application:
```bash
python app.py
```

5. Visit:
- http://localhost:5000
- http://localhost:5000/health

## Files

- `app.py` - Flask application
- `config.py` - Configuration
- `schema.sql` - Database schema
- `templates/base.html` - Base template
- `templates/index.html` - Home page
