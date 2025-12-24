from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models import User, Appointment, LabTest

def register_routes(app, login_manager):
    @login_manager.user_loader
    def load_user(user_id):
        return User.get_by_id(int(user_id))
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for('index'))
        
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '')
            
            if not username or not password:
                flash('Please enter username and password.', 'danger')
                return render_template('login.html')
            
            user = User.get_by_username(username)
            if user and user.check_password(password):
                login_user(user)
                return redirect(url_for('index'))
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
    
    @app.route('/')
    @login_required
    def index():
        if current_user.role == 'patient':
            lab_tests = LabTest.get_by_patient(current_user.id)
            return render_template('patient_lab_reports.html', lab_tests=lab_tests)
        elif current_user.role in ('staff', 'admin'):
            appointments = Appointment.get_by_staff(current_user.id)
            return render_template('staff_appointments.html', appointments=appointments)
        return redirect(url_for('login'))
    
    @app.route('/lab/<int:appointment_id>', methods=['GET', 'POST'])
    @login_required
    def manage_lab(appointment_id):
        if current_user.role not in ('staff', 'admin'):
            flash('Only staff can manage lab tests.', 'danger')
            return redirect(url_for('index'))
        
        appointment = Appointment.get_by_id(appointment_id)
        if not appointment or appointment['staff_id'] != current_user.id:
            flash('Appointment not found or unauthorized.', 'danger')
            return redirect(url_for('index'))
        
        if request.method == 'POST':
            action = request.form.get('action')
            
            if action == 'update':
                lab_test_id = request.form.get('lab_test_id')
                test_result = request.form.get('test_result')
                if lab_test_id and test_result:
                    try:
                        LabTest.update_result(int(lab_test_id), test_result)
                        flash('Lab result updated successfully.', 'success')
                    except Exception as e:
                        flash('Failed to update lab result.', 'danger')
            elif action == 'create':
                test_name = request.form.get('test_name')
                if test_name:
                    try:
                        LabTest.create(appointment_id, appointment['patient_id'], test_name)
                        flash('Lab test created successfully.', 'success')
                    except Exception as e:
                        flash('Failed to create lab test.', 'danger')
        
        lab_tests = LabTest.get_by_appointment(appointment_id)
        return render_template('manage_lab.html', appointment=appointment, lab_tests=lab_tests)

