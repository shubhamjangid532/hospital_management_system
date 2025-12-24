from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
import pymysql
from config import Config

class User(UserMixin):
    def __init__(self, id, username, email, password_hash, role):
        self.id = id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.role = role
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    @staticmethod
    def get_by_id(user_id):
        conn = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE
        )
        try:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
                user_data = cursor.fetchone()
                if user_data:
                    return User(
                        id=user_data['id'],
                        username=user_data['username'],
                        email=user_data['email'],
                        password_hash=user_data['password_hash'],
                        role=user_data['role']
                    )
                return None
        finally:
            conn.close()
    
    @staticmethod
    def get_by_username(username):
        conn = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE
        )
        try:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
                user_data = cursor.fetchone()
                if user_data:
                    return User(
                        id=user_data['id'],
                        username=user_data['username'],
                        email=user_data['email'],
                        password_hash=user_data['password_hash'],
                        role=user_data['role']
                    )
                return None
        finally:
            conn.close()
    
    @staticmethod
    def get_all_staff():
        conn = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE
        )
        try:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute("SELECT id, username, email FROM users WHERE role IN ('staff', 'admin') ORDER BY username")
                return cursor.fetchall()
        finally:
            conn.close()

class Hospital:
    @staticmethod
    def get_all():
        conn = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE
        )
        try:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute("SELECT * FROM hospitals ORDER BY name")
                return cursor.fetchall()
        finally:
            conn.close()

class Appointment:
    @staticmethod
    def get_by_patient(patient_id):
        conn = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE
        )
        try:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute("""
                    SELECT a.*, u.username as patient_name, s.username as staff_name, h.name as hospital_name
                    FROM appointments a
                    LEFT JOIN users u ON a.patient_id = u.id
                    LEFT JOIN users s ON a.staff_id = s.id
                    LEFT JOIN hospitals h ON a.hospital_id = h.id
                    WHERE a.patient_id = %s
                    ORDER BY a.appointment_date DESC
                """, (patient_id,))
                return cursor.fetchall()
        finally:
            conn.close()
    
    @staticmethod
    def get_by_staff(staff_id):
        conn = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE
        )
        try:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute("""
                    SELECT a.*, u.username as patient_name, h.name as hospital_name
                    FROM appointments a
                    LEFT JOIN users u ON a.patient_id = u.id
                    LEFT JOIN hospitals h ON a.hospital_id = h.id
                    WHERE a.staff_id = %s
                    ORDER BY a.appointment_date DESC
                """, (staff_id,))
                return cursor.fetchall()
        finally:
            conn.close()
    
    @staticmethod
    def get_by_id(appointment_id):
        conn = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE
        )
        try:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute("""
                    SELECT a.*, u.username as patient_name, s.username as staff_name, h.name as hospital_name
                    FROM appointments a
                    LEFT JOIN users u ON a.patient_id = u.id
                    LEFT JOIN users s ON a.staff_id = s.id
                    LEFT JOIN hospitals h ON a.hospital_id = h.id
                    WHERE a.id = %s
                """, (appointment_id,))
                return cursor.fetchone()
        finally:
            conn.close()
    
    @staticmethod
    def create(patient_id, staff_id, hospital_id, appointment_date):
        conn = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE
        )
        try:
            with conn.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO appointments (patient_id, staff_id, hospital_id, appointment_date, status)
                    VALUES (%s, %s, %s, %s, 'scheduled')
                """, (patient_id, staff_id, hospital_id, appointment_date))
                conn.commit()
                return cursor.lastrowid
        finally:
            conn.close()
    
    @staticmethod
    def update_status(appointment_id, status):
        conn = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE
        )
        try:
            with conn.cursor() as cursor:
                cursor.execute("UPDATE appointments SET status = %s WHERE id = %s", (status, appointment_id))
                conn.commit()
        finally:
            conn.close()

