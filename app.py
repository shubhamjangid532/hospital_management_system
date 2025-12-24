from flask import Flask, render_template, redirect, url_for
import pymysql
from config import Config
from extensions import login_manager
from flask_login import current_user

app = Flask(__name__)
app.config.from_object(Config)

login_manager.init_app(app)

from models.user import User

@login_manager.user_loader
def load_user(user_id):
    return User.get_by_id(int(user_id))

from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.staff import staff_bp
from routes.patient import patient_bp

app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(staff_bp)
app.register_blueprint(patient_bp)

@app.errorhandler(403)
def forbidden(error):
    return render_template('403.html'), 403

@app.route('/')
def index():
    if current_user.is_authenticated:
        if current_user.role == 'admin':
            return redirect(url_for('admin.dashboard'))
        elif current_user.role == 'staff':
            return redirect(url_for('staff.dashboard'))
        elif current_user.role == 'patient':
            return redirect(url_for('patient.dashboard'))
    return render_template('index.html')

@app.route('/health')
def health():
    try:
        conn = pymysql.connect(
            host=app.config['MYSQL_HOST'],
            port=app.config['MYSQL_PORT'],
            user=app.config['MYSQL_USER'],
            password=app.config['MYSQL_PASSWORD'],
            database=app.config['MYSQL_DATABASE']
        )
        conn.close()
        return {'status': 'healthy', 'database': 'connected'}, 200
    except Exception as e:
        return {'status': 'unhealthy', 'error': str(e)}, 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)

