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

class StaffAssignment:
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
                    SELECT sa.*, h.name as hospital_name
                    FROM staff_assignments sa
                    LEFT JOIN hospitals h ON sa.hospital_id = h.id
                    WHERE sa.staff_id = %s
                """, (staff_id,))
                return cursor.fetchall()
        finally:
            conn.close()

class Appointment:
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

class Consultation:
    @staticmethod
    def create(appointment_id, patient_id, staff_id, diagnosis, prescription, notes):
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
                    INSERT INTO consultations (appointment_id, patient_id, staff_id, diagnosis, prescription, notes)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (appointment_id, patient_id, staff_id, diagnosis, prescription, notes))
                conn.commit()
                return cursor.lastrowid
        finally:
            conn.close()

class LabTest:
    @staticmethod
    def get_by_appointment(appointment_id):
        conn = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE
        )
        try:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute("SELECT * FROM lab_tests WHERE appointment_id = %s", (appointment_id,))
                return cursor.fetchall()
        finally:
            conn.close()
    
    @staticmethod
    def create(appointment_id, patient_id, test_name):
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
                    INSERT INTO lab_tests (appointment_id, patient_id, test_name, status)
                    VALUES (%s, %s, %s, 'pending')
                """, (appointment_id, patient_id, test_name))
                conn.commit()
                return cursor.lastrowid
        finally:
            conn.close()
    
    @staticmethod
    def update_result(lab_test_id, test_result):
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
                    UPDATE lab_tests SET test_result = %s, status = 'completed'
                    WHERE id = %s
                """, (test_result, lab_test_id))
                conn.commit()
        finally:
            conn.close()

