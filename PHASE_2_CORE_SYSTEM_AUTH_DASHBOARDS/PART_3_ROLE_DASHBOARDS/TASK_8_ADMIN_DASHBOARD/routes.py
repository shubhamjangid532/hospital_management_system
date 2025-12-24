from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models import User, Hospital, StaffAssignment
from decorators import admin_required

def register_routes(app, login_manager):
    @login_manager.user_loader
    def load_user(user_id):
        return User.get_by_id(int(user_id))
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for('admin_dashboard'))
        
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '')
            
            if not username or not password:
                flash('Please enter username and password.', 'danger')
                return render_template('login.html')
            
            user = User.get_by_username(username)
            if user and user.check_password(password):
                if user.role != 'admin':
                    flash('Access denied. Admin only.', 'danger')
                    return render_template('login.html')
                login_user(user)
                return redirect(url_for('admin_dashboard'))
            else:
                flash('Invalid username or password.', 'danger')
                return render_template('login.html')
        
        return render_template('login.html')
    
    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        flash('You have been logged out.', 'info')
        return redirect(url_for('login'))
    
    @app.route('/admin/dashboard')
    @login_required
    @admin_required
    def admin_dashboard():
        hospitals = Hospital.get_all()
        staff_members = User.get_all_staff()
        assignments = StaffAssignment.get_all()
        return render_template('admin_dashboard.html',
                             hospitals=hospitals,
                             staff_members=staff_members,
                             assignments=assignments)
    
    @app.route('/admin/hospital/create', methods=['GET', 'POST'])
    @login_required
    @admin_required
    def create_hospital():
        if request.method == 'POST':
            name = request.form.get('name', '').strip()
            address = request.form.get('address', '').strip()
            phone = request.form.get('phone', '').strip()
            
            if not name:
                flash('Hospital name is required.', 'danger')
                return render_template('create_hospital.html', name=name, address=address, phone=phone)
            
            try:
                Hospital.create(name, address, phone if phone else None)
                flash('Hospital created successfully.', 'success')
                return redirect(url_for('admin_dashboard'))
            except Exception as e:
                flash('Failed to create hospital.', 'danger')
                return render_template('create_hospital.html', name=name, address=address, phone=phone)
        
        return render_template('create_hospital.html')
    
    @app.route('/admin/staff/create', methods=['GET', 'POST'])
    @login_required
    @admin_required
    def create_staff():
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            email = request.form.get('email', '').strip()
            password = request.form.get('password', '')
            
            if not username or not email or not password:
                flash('All fields are required.', 'danger')
                return render_template('create_staff.html', username=username, email=email)
            
            if User.get_by_username(username):
                flash('Username already exists.', 'danger')
                return render_template('create_staff.html', username=username, email=email)
            
            try:
                User.create(username, email, password, 'staff')
                flash('Staff member created successfully.', 'success')
                return redirect(url_for('admin_dashboard'))
            except Exception as e:
                flash('Failed to create staff member.', 'danger')
                return render_template('create_staff.html', username=username, email=email)
        
        return render_template('create_staff.html')
    
    @app.route('/admin/staff/assign', methods=['GET', 'POST'])
    @login_required
    @admin_required
    def assign_staff():
        if request.method == 'POST':
            staff_id = request.form.get('staff_id')
            hospital_id = request.form.get('hospital_id')
            module = request.form.get('module')
            
            if not staff_id or not hospital_id or not module:
                flash('All fields are required.', 'danger')
                return redirect(url_for('assign_staff'))
            
            try:
                StaffAssignment.create(int(staff_id), int(hospital_id), module)
                flash('Staff assigned successfully.', 'success')
                return redirect(url_for('admin_dashboard'))
            except Exception as e:
                flash('Failed to assign staff.', 'danger')
                return redirect(url_for('assign_staff'))
        
        hospitals = Hospital.get_all()
        staff_members = User.get_all_staff()
        return render_template('assign_staff.html',
                             hospitals=hospitals,
                             staff_members=staff_members)

