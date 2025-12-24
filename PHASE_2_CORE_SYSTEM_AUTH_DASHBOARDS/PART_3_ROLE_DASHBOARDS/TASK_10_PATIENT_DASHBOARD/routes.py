from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models import User, Hospital, Appointment, Consultation, LabTest
from decorators import patient_required

def register_routes(app, login_manager):
    @login_manager.user_loader
    def load_user(user_id):
        return User.get_by_id(int(user_id))
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for('patient_dashboard'))
        
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '')
            
            if not username or not password:
                flash('Please enter username and password.', 'danger')
                return render_template('login.html')
            
            user = User.get_by_username(username)
            if user and user.check_password(password):
                if user.role not in ('patient', 'admin'):
                    flash('Access denied. Patient only.', 'danger')
                    return render_template('login.html')
                login_user(user)
                return redirect(url_for('patient_dashboard'))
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
    
    @app.route('/patient/dashboard')
    @login_required
    @patient_required
    def patient_dashboard():
        appointments = Appointment.get_by_patient(current_user.id)
        consultations = Consultation.get_by_patient(current_user.id)
        lab_tests = LabTest.get_by_patient(current_user.id)
        return render_template('patient_dashboard.html',
                             appointments=appointments,
                             consultations=consultations,
                             lab_tests=lab_tests)
    
    @app.route('/patient/appointments')
    @login_required
    @patient_required
    def appointments():
        appointments = Appointment.get_by_patient(current_user.id)
        return render_template('appointments.html', appointments=appointments)
    
    @app.route('/patient/appointment/book', methods=['GET', 'POST'])
    @login_required
    @patient_required
    def book_appointment():
        if request.method == 'POST':
            staff_id = request.form.get('staff_id')
            hospital_id = request.form.get('hospital_id')
            appointment_date = request.form.get('appointment_date')
            
            if not staff_id or not hospital_id or not appointment_date:
                flash('All fields are required.', 'danger')
                hospitals = Hospital.get_all()
                staff_members = User.get_all_staff()
                return render_template('book_appointment.html',
                                     hospitals=hospitals,
                                     staff_members=staff_members)
            
            try:
                Appointment.create(current_user.id, int(staff_id), int(hospital_id), appointment_date)
                flash('Appointment booked successfully.', 'success')
                return redirect(url_for('appointments'))
            except Exception as e:
                flash('Failed to book appointment.', 'danger')
                hospitals = Hospital.get_all()
                staff_members = User.get_all_staff()
                return render_template('book_appointment.html',
                                     hospitals=hospitals,
                                     staff_members=staff_members)
        
        hospitals = Hospital.get_all()
        staff_members = User.get_all_staff()
        return render_template('book_appointment.html',
                             hospitals=hospitals,
                             staff_members=staff_members)
    
    @app.route('/patient/consultations')
    @login_required
    @patient_required
    def consultations():
        consultations = Consultation.get_by_patient(current_user.id)
        return render_template('consultations.html', consultations=consultations)
    
    @app.route('/patient/lab-reports')
    @login_required
    @patient_required
    def lab_reports():
        lab_tests = LabTest.get_by_patient(current_user.id)
        return render_template('lab_reports.html', lab_tests=lab_tests)

