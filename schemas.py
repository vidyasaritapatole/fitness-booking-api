from pydantic import BaseModel, EmailStr
from datetime import datetime


# =========================
# USER SCHEMAS
# =========================

class UserSignup(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes = True

# =========================
# FITNESS CLASS SCHEMAS
# =========================

class ClassCreate(BaseModel):
    name: str
    dateTime: datetime
    instructor: str
    availableSlots: int


class ClassResponse(BaseModel):
    id: int
    name: str
    dateTime: datetime
    instructor: str
    availableSlots: int

    class Config:
        from_attributes = True

# =========================
# BOOKING SCHEMAS
# =========================

class BookingCreate(BaseModel):
    class_id: int
    client_name: str
    client_email: EmailStr


class BookingResponse(BaseModel):
    id: int
    class_id: int
    client_name: str
    client_email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True
