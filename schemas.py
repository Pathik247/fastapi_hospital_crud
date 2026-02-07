from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

# Doctor Models
class DoctorCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: Optional[str] = None
    specialization: str
    license_number: str
    experience_years: Optional[int] = None
    availability_status: Optional[str] = "available"

class DoctorUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    specialization: Optional[str] = None
    license_number: Optional[str] = None
    experience_years: Optional[int] = None
    availability_status: Optional[str] = None

class DoctorResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    phone: Optional[str]
    specialization: str
    license_number: str
    experience_years: Optional[int]
    availability_status: str
    created_at: datetime
    updated_at: datetime
