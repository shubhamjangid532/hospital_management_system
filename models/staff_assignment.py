import pymysql
from config import Config

class StaffAssignment:
    def __init__(self, id, staff_id, hospital_id, module, created_at=None):
        self.id = id
        self.staff_id = staff_id
        self.hospital_id = hospital_id
        self.module = module
        self.created_at = created_at
    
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
                    SELECT sa.*, h.name as hospital_name, u.username as staff_name
                    FROM staff_assignments sa
                    LEFT JOIN hospitals h ON sa.hospital_id = h.id
                    LEFT JOIN users u ON sa.staff_id = u.id
                    WHERE sa.staff_id = %s
                """, (staff_id,))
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

