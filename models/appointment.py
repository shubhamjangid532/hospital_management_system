import pymysql
from config import Config
from datetime import datetime

class Appointment:
    def __init__(self, id, patient_id, staff_id, hospital_id, appointment_date, status, created_at=None):
        self.id = id
        self.patient_id = patient_id
        self.staff_id = staff_id
        self.hospital_id = hospital_id
        self.appointment_date = appointment_date
        self.status = status
        self.created_at = created_at
    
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

