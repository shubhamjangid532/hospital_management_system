from flask import Blueprint, render_template, request, redirect, url_for, flash
from utils.permissions import staff_required
from flask_login import login_required, current_user
from models.staff_assignment import StaffAssignment
from models.appointment import Appointment
from models.consultation import Consultation
from models.lab import LabTest
from models.hospital import Hospital
from utils.validators import validate_required_fields

staff_bp = Blueprint('staff', __name__)

@staff_bp.route('/staff/dashboard')
@login_required
@staff_required
def dashboard():
    assignments = StaffAssignment.get_by_staff(current_user.id)
    appointments = Appointment.get_by_staff(current_user.id)
    return render_template('staff/dashboard.html', 
                         assignments=assignments,
                         appointments=appointments)

@staff_bp.route('/staff/appointments')
@login_required
@staff_required
def appointments():
    appointments = Appointment.get_by_staff(current_user.id)
    return render_template('staff/appointments.html', appointments=appointments)

@staff_bp.route('/staff/appointment/<int:appointment_id>/consultation', methods=['GET', 'POST'])
@login_required
@staff_required
def add_consultation(appointment_id):
    appointments = Appointment.get_by_staff(current_user.id)
    appointment = next((a for a in appointments if a['id'] == appointment_id), None)
    
    if not appointment:
        flash('Appointment not found.', 'danger')
        return redirect(url_for('staff.appointments'))
    
    if request.method == 'POST':
        diagnosis = request.form.get('diagnosis', '').strip()
        prescription = request.form.get('prescription', '').strip()
        notes = request.form.get('notes', '').strip()
        
        if not diagnosis:
            flash('Diagnosis is required.', 'danger')
            return render_template('staff/add_consultation.html', appointment=appointment)
        
        try:
            Consultation.create(appointment_id, appointment['patient_id'], current_user.id, diagnosis, prescription, notes)
            Appointment.update_status(appointment_id, 'completed')
            flash('Consultation added successfully.', 'success')
            return redirect(url_for('staff.appointments'))
        except Exception as e:
            flash('Failed to add consultation.', 'danger')
    
    return render_template('staff/add_consultation.html', appointment=appointment)

@staff_bp.route('/staff/appointment/<int:appointment_id>/lab', methods=['GET', 'POST'])
@login_required
@staff_required
def update_lab(appointment_id):
    appointments = Appointment.get_by_staff(current_user.id)
    appointment = next((a for a in appointments if a['id'] == appointment_id), None)
    
    if not appointment:
        flash('Appointment not found.', 'danger')
        return redirect(url_for('staff.appointments'))
    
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
    return render_template('staff/update_lab.html', appointment=appointment, lab_tests=lab_tests)

