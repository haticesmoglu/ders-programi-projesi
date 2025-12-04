from fastapi import FastAPI, HTTPException
from models import LoginRequest, LoginResponse
from database import get_db_connection

app = FastAPI(title="Ders Programı Sistemi API")

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # istersen buraya Live Server adresini yazabilirsin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Veritabanından kullanıcı çekme fonksiyonu

def get_user_by_email(email: str):
    conn = get_db_connection()
    if conn is None:
        raise HTTPException(status_code=500, detail="Veritabanına bağlanılamadı")

    cur = conn.cursor()
    cur.execute("""
        SELECT id, full_name, email, password_hash, role, department_id
        FROM users
        WHERE email = %s
    """, (email,))
    user = cur.fetchone()
    cur.close()
    conn.close()
    return user  # tuple: (id, full_name, email, password_hash, role, department_id)


# LOGIN endpoint

@app.post("/api/login", response_model=LoginResponse)
def login(data: LoginRequest):
    user = get_user_by_email(data.email)
    if not user:
        raise HTTPException(status_code=401, detail="Email bulunamadı")

    # user[3] = password_hash
    if user[3] != data.password:
        raise HTTPException(status_code=401, detail="Şifre yanlış")

    return {
        "message": "Giriş başarılı",
        "role": user[4]  # role kolonu
    }


# DASHBOARD endpoint

@app.get("/api/dashboard/{role}")
def dashboard(role: str):
    if role == "admin":
        return {"msg": "Admin paneline hoş geldin"}
    elif role == "department_rep":
        return {"msg": "Bölüm yetkilisi paneli"}
    elif role == "dean":
        return {"msg": "Dekan paneli"}
    else:
        raise HTTPException(status_code=404, detail="Rol bulunmadı")


# ROOT endpoint

@app.get("/")
def root():
    return {"message": "Backend çalışıyor!"}
