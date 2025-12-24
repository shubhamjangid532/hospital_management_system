from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models import User, Appointment, Consultation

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
            consultations = Consultation.get_by_patient(current_user.id)
            return render_template('patient_consultations.html', consultations=consultations)
        elif current_user.role in ('staff', 'admin'):
            appointments = Appointment.get_by_staff(current_user.id)
            return render_template('staff_appointments.html', appointments=appointments)
        return redirect(url_for('login'))
    
    @app.route('/consultation/add/<int:appointment_id>', methods=['GET', 'POST'])
    @login_required
    def add_consultation(appointment_id):
        if current_user.role not in ('staff', 'admin'):
            flash('Only staff can add consultations.', 'danger')
            return redirect(url_for('index'))
        
        appointment = Appointment.get_by_id(appointment_id)
        if not appointment or appointment['staff_id'] != current_user.id:
            flash('Appointment not found or unauthorized.', 'danger')
            return redirect(url_for('index'))
        
        if request.method == 'POST':
            diagnosis = request.form.get('diagnosis', '').strip()
            prescription = request.form.get('prescription', '').strip()
            notes = request.form.get('notes', '').strip()
            
            if not diagnosis:
                flash('Diagnosis is required.', 'danger')
                return render_template('add_consultation.html', appointment=appointment)
            
            try:
                Consultation.create(appointment_id, appointment['patient_id'], current_user.id, diagnosis, prescription, notes)
                flash('Consultation added successfully.', 'success')
                return redirect(url_for('index'))
            except Exception as e:
                flash('Failed to add consultation.', 'danger')
        
        return render_template('add_consultation.html', appointment=appointment)

