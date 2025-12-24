import pymysql
from config import Config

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
    def get_by_id(hospital_id):
        conn = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE
        )
        try:
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute("SELECT * FROM hospitals WHERE id = %s", (hospital_id,))
                row = cursor.fetchone()
                if row:
                    return Hospital(**row)
                return None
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

