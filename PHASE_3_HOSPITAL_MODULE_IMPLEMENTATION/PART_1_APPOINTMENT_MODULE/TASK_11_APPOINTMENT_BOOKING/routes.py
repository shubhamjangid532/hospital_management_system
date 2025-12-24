from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models import User, Hospital, Appointment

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
            appointments = Appointment.get_by_patient(current_user.id)
            return render_template('patient_appointments.html', appointments=appointments)
        elif current_user.role in ('staff', 'admin'):
            appointments = Appointment.get_by_staff(current_user.id)
            return render_template('staff_appointments.html', appointments=appointments)
        return redirect(url_for('login'))
    
    @app.route('/appointment/book', methods=['GET', 'POST'])
    @login_required
    def book_appointment():
        if current_user.role != 'patient':
            flash('Only patients can book appointments.', 'danger')
            return redirect(url_for('index'))
        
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
                return redirect(url_for('index'))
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
    
    @app.route('/appointment/<int:appointment_id>/update-status', methods=['POST'])
    @login_required
    def update_status(appointment_id):
        if current_user.role not in ('staff', 'admin'):
            flash('Only staff can update appointment status.', 'danger')
            return redirect(url_for('index'))
        
        status = request.form.get('status')
        if status not in ('scheduled', 'completed', 'cancelled'):
            flash('Invalid status.', 'danger')
            return redirect(url_for('index'))
        
        appointment = Appointment.get_by_id(appointment_id)
        if not appointment or appointment['staff_id'] != current_user.id:
            flash('Appointment not found or unauthorized.', 'danger')
            return redirect(url_for('index'))
        
        try:
            Appointment.update_status(appointment_id, status)
            flash('Appointment status updated successfully.', 'success')
        except Exception as e:
            flash('Failed to update appointment status.', 'danger')
        
        return redirect(url_for('index'))

