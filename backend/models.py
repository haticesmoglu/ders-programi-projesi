from pydantic import BaseModel

# Login istek 
class LoginRequest(BaseModel):
    email: str
    password: str

# Login cevap 
class LoginResponse(BaseModel):
    message: str
    role: str
