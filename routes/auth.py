from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models.user import User
from utils.validators import validate_email, validate_password, validate_required_fields

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        role = request.form.get('role', 'patient')
        
        is_valid, missing = validate_required_fields(request.form, ['username', 'email', 'password', 'confirm_password'])
        if not is_valid:
            flash(f'Missing required fields: {", ".join(missing)}', 'danger')
            return render_template('auth/register.html', username=username, email=email)
        
        if len(username) < 3:
            flash('Username must be at least 3 characters long.', 'danger')
            return render_template('auth/register.html', username=username, email=email)
        
        if not validate_email(email):
            flash('Invalid email format.', 'danger')
            return render_template('auth/register.html', username=username, email=email)
        
        is_valid, error = validate_password(password)
        if not is_valid:
            flash(error, 'danger')
            return render_template('auth/register.html', username=username, email=email)
        
        if password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return render_template('auth/register.html', username=username, email=email)
        
        if User.get_by_username(username):
            flash('Username already exists.', 'danger')
            return render_template('auth/register.html', username=username, email=email)
        
        try:
            User.create(username, email, password, role)
            flash('Registration successful. Please log in.', 'success')
            return redirect(url_for('auth.login'))
        except Exception as e:
            flash('Registration failed. Please try again.', 'danger')
            return render_template('auth/register.html', username=username, email=email)
    
    return render_template('auth/register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if not username or not password:
            flash('Please enter username and password.', 'danger')
            return render_template('auth/login.html')
        
        user = User.get_by_username(username)
        if user and user.check_password(password):
            login_user(user)
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('index'))
        else:
            flash('Invalid username or password.', 'danger')
            return render_template('auth/login.html')
    
    return render_template('auth/login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

