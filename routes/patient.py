from flask import Blueprint, render_template, request, redirect, url_for, flash
from utils.permissions import patient_required
from flask_login import login_required, current_user
from models.appointment import Appointment
from models.consultation import Consultation
from models.lab import LabTest
from models.hospital import Hospital
from models.user import User
from utils.validators import validate_date, validate_required_fields

patient_bp = Blueprint('patient', __name__)

@patient_bp.route('/patient/dashboard')
@login_required
@patient_required
def dashboard():
    appointments = Appointment.get_by_patient(current_user.id)
    consultations = Consultation.get_by_patient(current_user.id)
    lab_tests = LabTest.get_by_patient(current_user.id)
    return render_template('patient/dashboard.html',
                         appointments=appointments,
                         consultations=consultations,
                         lab_tests=lab_tests)

@patient_bp.route('/patient/appointments')
@login_required
@patient_required
def appointments():
    appointments = Appointment.get_by_patient(current_user.id)
    return render_template('patient/appointments.html', appointments=appointments)

@patient_bp.route('/patient/appointment/book', methods=['GET', 'POST'])
@login_required
@patient_required
def book_appointment():
    if request.method == 'POST':
        staff_id = request.form.get('staff_id')
        hospital_id = request.form.get('hospital_id')
        appointment_date = request.form.get('appointment_date')
        
        is_valid, missing = validate_required_fields(request.form, ['staff_id', 'hospital_id', 'appointment_date'])
        if not is_valid:
            flash(f'Missing required fields: {", ".join(missing)}', 'danger')
            hospitals = Hospital.get_all()
            staff_members = User.get_all_staff()
            return render_template('patient/book_appointment.html',
                                 hospitals=hospitals,
                                 staff_members=staff_members,
                                 staff_id=staff_id,
                                 hospital_id=hospital_id,
                                 appointment_date=appointment_date)
        
        is_valid, error = validate_date(appointment_date)
        if not is_valid:
            flash(error, 'danger')
            hospitals = Hospital.get_all()
            staff_members = User.get_all_staff()
            return render_template('patient/book_appointment.html',
                                 hospitals=hospitals,
                                 staff_members=staff_members,
                                 staff_id=staff_id,
                                 hospital_id=hospital_id)
        
        try:
            Appointment.create(current_user.id, int(staff_id), int(hospital_id), appointment_date)
            flash('Appointment booked successfully.', 'success')
            return redirect(url_for('patient.appointments'))
        except Exception as e:
            flash('Failed to book appointment. Please try again.', 'danger')
            hospitals = Hospital.get_all()
            staff_members = User.get_all_staff()
            return render_template('patient/book_appointment.html',
                                 hospitals=hospitals,
                                 staff_members=staff_members)
    
    hospitals = Hospital.get_all()
    staff_members = User.get_all_staff()
    return render_template('patient/book_appointment.html',
                         hospitals=hospitals,
                         staff_members=staff_members)

@patient_bp.route('/patient/consultations')
@login_required
@patient_required
def consultations():
    consultations = Consultation.get_by_patient(current_user.id)
    return render_template('patient/consultations.html', consultations=consultations)

@patient_bp.route('/patient/lab-reports')
@login_required
@patient_required
def lab_reports():
    lab_tests = LabTest.get_by_patient(current_user.id)
    return render_template('patient/lab_reports.html', lab_tests=lab_tests)

