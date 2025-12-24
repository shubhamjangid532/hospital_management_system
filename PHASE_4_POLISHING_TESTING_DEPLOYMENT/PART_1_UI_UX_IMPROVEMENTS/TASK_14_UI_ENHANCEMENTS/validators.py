import re
from datetime import datetime

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    if len(password) < 6:
        return False, 'Password must be at least 6 characters long.'
    return True, None

def validate_required_fields(form_data, required_fields):
    missing = [field for field in required_fields if not form_data.get(field)]
    return missing == [], missing

