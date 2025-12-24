import pymysql
from config import Config

class LabTest:
    def __init__(self, id, appointment_id, patient_id, test_name, test_result, status, created_at=None):
        self.id = id
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.test_name = test_name
        self.test_result = test_result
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
                    SELECT l.*, h.name as hospital_name
                    FROM lab_tests l
                    LEFT JOIN appointments a ON l.appointment_id = a.id
                    LEFT JOIN hospitals h ON a.hospital_id = h.id
                    WHERE l.patient_id = %s
                    ORDER BY l.created_at DESC
                """, (patient_id,))
                return cursor.fetchall()
        finally:
            conn.close()
    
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

