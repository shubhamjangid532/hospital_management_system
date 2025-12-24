from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models import User, StaffAssignment, Appointment, Consultation, LabTest
from decorators import staff_required

def register_routes(app, login_manager):
    @login_manager.user_loader
    def load_user(user_id):
        return User.get_by_id(int(user_id))
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for('staff_dashboard'))
        
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '')
            
            if not username or not password:
                flash('Please enter username and password.', 'danger')
                return render_template('login.html')
            
            user = User.get_by_username(username)
            if user and user.check_password(password):
                if user.role not in ('staff', 'admin'):
                    flash('Access denied. Staff only.', 'danger')
                    return render_template('login.html')
                login_user(user)
                return redirect(url_for('staff_dashboard'))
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
    
    @app.route('/staff/dashboard')
    @login_required
    @staff_required
    def staff_dashboard():
        assignments = StaffAssignment.get_by_staff(current_user.id)
        appointments = Appointment.get_by_staff(current_user.id)
        return render_template('staff_dashboard.html',
                             assignments=assignments,
                             appointments=appointments)
    
    @app.route('/staff/appointments')
    @login_required
    @staff_required
    def appointments():
        appointments = Appointment.get_by_staff(current_user.id)
        return render_template('appointments.html', appointments=appointments)
    
    @app.route('/staff/appointment/<int:appointment_id>/consultation', methods=['GET', 'POST'])
    @login_required
    @staff_required
    def add_consultation(appointment_id):
        appointments = Appointment.get_by_staff(current_user.id)
        appointment = next((a for a in appointments if a['id'] == appointment_id), None)
        
        if not appointment:
            flash('Appointment not found.', 'danger')
            return redirect(url_for('appointments'))
        
        if request.method == 'POST':
            diagnosis = request.form.get('diagnosis', '').strip()
            prescription = request.form.get('prescription', '').strip()
            notes = request.form.get('notes', '').strip()
            
            if not diagnosis:
                flash('Diagnosis is required.', 'danger')
                return render_template('add_consultation.html', appointment=appointment)
            
            try:
                Consultation.create(appointment_id, appointment['patient_id'], current_user.id, diagnosis, prescription, notes)
                Appointment.update_status(appointment_id, 'completed')
                flash('Consultation added successfully.', 'success')
                return redirect(url_for('appointments'))
            except Exception as e:
                flash('Failed to add consultation.', 'danger')
        
        return render_template('add_consultation.html', appointment=appointment)
    
    @app.route('/staff/appointment/<int:appointment_id>/lab', methods=['GET', 'POST'])
    @login_required
    @staff_required
    def update_lab(appointment_id):
        appointments = Appointment.get_by_staff(current_user.id)
        appointment = next((a for a in appointments if a['id'] == appointment_id), None)
        
        if not appointment:
            flash('Appointment not found.', 'danger')
            return redirect(url_for('appointments'))
        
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
        return render_template('update_lab.html', appointment=appointment, lab_tests=lab_tests)

