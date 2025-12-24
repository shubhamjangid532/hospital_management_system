import re
from datetime import datetime

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    if len(password) < 6:
        return False, 'Password must be at least 6 characters long.'
    return True, None

def validate_phone(phone):
    if not phone:
        return True
    pattern = r'^[\d\s\-\+\(\)]+$'
    return re.match(pattern, phone) is not None

def validate_date(date_string, date_format='%Y-%m-%dT%H:%M'):
    try:
        date_obj = datetime.strptime(date_string, date_format)
        if date_obj < datetime.now():
            return False, 'Date must be in the future.'
        return True, None
    except ValueError:
        return False, 'Invalid date format.'

def validate_required_fields(form_data, required_fields):
    missing = [field for field in required_fields if not form_data.get(field)]
    return missing == [], missing

