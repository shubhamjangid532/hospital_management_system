from flask import Flask, redirect
from flask_login import LoginManager
from config import Config
from routes import register_routes

app = Flask(__name__)
app.config.from_object(Config)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'info'

register_routes(app, login_manager)

@app.route('/')
def index():
    return redirect('login')

@app.errorhandler(403)
def forbidden(error):
    from flask import render_template
    return render_template('403.html'), 403

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

