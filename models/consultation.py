import pymysql
from config import Config

class Consultation:
    def __init__(self, id, appointment_id, patient_id, staff_id, diagnosis, prescription, notes, created_at=None):
        self.id = id
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.staff_id = staff_id
        self.diagnosis = diagnosis
        self.prescription = prescription
        self.notes = notes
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
                    SELECT c.*, u.username as staff_name, h.name as hospital_name
                    FROM consultations c
                    LEFT JOIN users u ON c.staff_id = u.id
                    LEFT JOIN appointments a ON c.appointment_id = a.id
                    LEFT JOIN hospitals h ON a.hospital_id = h.id
                    WHERE c.patient_id = %s
                    ORDER BY c.created_at DESC
                """, (patient_id,))
                return cursor.fetchall()
        finally:
            conn.close()
    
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

