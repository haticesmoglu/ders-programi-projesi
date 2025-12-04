import psycopg2

DB_PARAMS = {
    "host": "localhost",
    "database": "ders_programi",
    "user": "postgres",
    "password": "1967"  # kendi şifreni buraya yaz
}

def get_db_connection():
    """Veritabanı bağlantısını döndürür"""
    try:
        return psycopg2.connect(**DB_PARAMS)
    except Exception as e:
        print("Veritabanı bağlantı hatası:", e)
        return None
