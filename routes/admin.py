from flask import Blueprint, render_template, request, redirect, url_for, flash
from utils.permissions import admin_required
from flask_login import login_required, current_user
from models.hospital import Hospital
from models.user import User
from models.staff_assignment import StaffAssignment
from utils.validators import validate_email, validate_password, validate_phone, validate_required_fields

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/admin/dashboard')
@login_required
@admin_required
def dashboard():
    hospitals = Hospital.get_all()
    staff_members = User.get_all_staff() if hasattr(User, 'get_all_staff') else []
    assignments = StaffAssignment.get_all()
    return render_template('admin/dashboard.html', 
                         hospitals=hospitals, 
                         staff_members=staff_members,
                         assignments=assignments)

@admin_bp.route('/admin/hospital/create', methods=['GET', 'POST'])
@login_required
@admin_required
def create_hospital():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        address = request.form.get('address', '').strip()
        phone = request.form.get('phone', '').strip()
        
        if not name:
            flash('Hospital name is required.', 'danger')
            return render_template('admin/create_hospital.html', name=name, address=address, phone=phone)
        
        if phone and not validate_phone(phone):
            flash('Invalid phone number format.', 'danger')
            return render_template('admin/create_hospital.html', name=name, address=address, phone=phone)
        
        try:
            Hospital.create(name, address, phone if phone else None)
            flash('Hospital created successfully.', 'success')
            return redirect(url_for('admin.dashboard'))
        except Exception as e:
            flash('Failed to create hospital. Hospital name may already exist.', 'danger')
            return render_template('admin/create_hospital.html', name=name, address=address, phone=phone)
    
    return render_template('admin/create_hospital.html')

@admin_bp.route('/admin/staff/create', methods=['GET', 'POST'])
@login_required
@admin_required
def create_staff():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        
        is_valid, missing = validate_required_fields(request.form, ['username', 'email', 'password'])
        if not is_valid:
            flash(f'Missing required fields: {", ".join(missing)}', 'danger')
            return render_template('admin/create_staff.html', username=username, email=email)
        
        if len(username) < 3:
            flash('Username must be at least 3 characters long.', 'danger')
            return render_template('admin/create_staff.html', username=username, email=email)
        
        if not validate_email(email):
            flash('Invalid email format.', 'danger')
            return render_template('admin/create_staff.html', username=username, email=email)
        
        is_valid, error = validate_password(password)
        if not is_valid:
            flash(error, 'danger')
            return render_template('admin/create_staff.html', username=username, email=email)
        
        if User.get_by_username(username):
            flash('Username already exists.', 'danger')
            return render_template('admin/create_staff.html', username=username, email=email)
        
        try:
            User.create(username, email, password, 'staff')
            flash('Staff member created successfully.', 'success')
            return redirect(url_for('admin.dashboard'))
        except Exception as e:
            flash('Failed to create staff member.', 'danger')
            return render_template('admin/create_staff.html', username=username, email=email)
    
    return render_template('admin/create_staff.html')

@admin_bp.route('/admin/staff/assign', methods=['GET', 'POST'])
@login_required
@admin_required
def assign_staff():
    if request.method == 'POST':
        staff_id = request.form.get('staff_id')
        hospital_id = request.form.get('hospital_id')
        module = request.form.get('module')
        
        if not staff_id or not hospital_id or not module:
            flash('All fields are required.', 'danger')
            return redirect(url_for('admin.assign_staff'))
        
        try:
            StaffAssignment.create(int(staff_id), int(hospital_id), module)
            flash('Staff assigned successfully.', 'success')
            return redirect(url_for('admin.dashboard'))
        except Exception as e:
            flash('Failed to assign staff.', 'danger')
            return redirect(url_for('admin.assign_staff'))
    
    hospitals = Hospital.get_all()
    staff_members = User.get_all_staff() if hasattr(User, 'get_all_staff') else []
    return render_template('admin/assign_staff.html', 
                         hospitals=hospitals, 
                         staff_members=staff_members)

