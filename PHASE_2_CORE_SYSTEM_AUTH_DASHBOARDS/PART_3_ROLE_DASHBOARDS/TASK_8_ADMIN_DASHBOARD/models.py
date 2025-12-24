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
    def create(username, email, password, role='patient'):
        password_hash = generate_password_hash(password)
        conn = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE
        )
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO users (username, email, password_hash, role) VALUES (%s, %s, %s, %s)",
                    (username, email, password_hash, role)
                )
                conn.commit()
                return cursor.lastrowid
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
                cursor.execute("SELECT id, username, email, role FROM users WHERE role IN ('staff', 'admin') ORDER BY username")
                return cursor.fetchall()
        finally:
            conn.close()

class Hospital:
    def __init__(self, id, name, address, phone, created_at=None):
        self.id = id
        self.name = name
        self.address = address
        self.phone = phone
        self.created_at = created_at
    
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
                return [Hospital(**row) for row in cursor.fetchall()]
        finally:
            conn.close()
    
    @staticmethod
    def create(name, address, phone):
        conn = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE
        )
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO hospitals (name, address, phone) VALUES (%s, %s, %s)",
                    (name, address, phone)
                )
                conn.commit()
                return cursor.lastrowid
        finally:
            conn.close()

class StaffAssignment:
    def __init__(self, id, staff_id, hospital_id, module, created_at=None):
        self.id = id
        self.staff_id = staff_id
        self.hospital_id = hospital_id
        self.module = module
        self.created_at = created_at
    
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
                cursor.execute("""
                    SELECT sa.*, h.name as hospital_name, u.username as staff_name
                    FROM staff_assignments sa
                    LEFT JOIN hospitals h ON sa.hospital_id = h.id
                    LEFT JOIN users u ON sa.staff_id = u.id
                    ORDER BY sa.created_at DESC
                """)
                return cursor.fetchall()
        finally:
            conn.close()
    
    @staticmethod
    def create(staff_id, hospital_id, module):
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
                    INSERT INTO staff_assignments (staff_id, hospital_id, module)
                    VALUES (%s, %s, %s)
                    ON DUPLICATE KEY UPDATE module = VALUES(module)
                """, (staff_id, hospital_id, module))
                conn.commit()
                return cursor.lastrowid
        finally:
            conn.close()

