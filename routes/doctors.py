from fastapi import APIRouter, HTTPException, status
from schemas import DoctorCreate, DoctorUpdate, DoctorResponse
from database import execute_query, execute_update, execute_update_return_id

router = APIRouter(prefix="/api/doctors", tags=["Doctors"])

# CREATE - Add a new doctor
@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_doctor(doctor: DoctorCreate):
    """Create a new doctor"""
    try:
        query = """
        INSERT INTO doctors (first_name, last_name, email, phone, specialization, license_number, experience_years, availability_status)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING id
        """
        doctor_id = execute_update_return_id(query, (
            doctor.first_name,
            doctor.last_name,
            doctor.email,
            doctor.phone,
            doctor.specialization,
            doctor.license_number,
            doctor.experience_years,
            doctor.availability_status
        ))
        return {"id": doctor_id, "message": "Doctor created successfully"}
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))

# READ - Get all doctors
@router.get("/", response_model=list)
async def get_all_doctors():
    """Get all doctors"""
    try:
        query = "SELECT * FROM doctors ORDER BY id DESC"
        doctors = execute_query(query, fetch_all=True)
        return doctors if doctors else []
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# READ - Get doctor by ID
@router.get("/{doctor_id}", response_model=dict)
async def get_doctor(doctor_id: int):
    """Get a specific doctor by ID"""
    try:
        query = "SELECT * FROM doctors WHERE id = %s"
        doctor = execute_query(query, (doctor_id,), fetch_one=True, fetch_all=False)
        if not doctor:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Doctor with ID {doctor_id} not found")
        return doctor
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# READ - Get doctors by specialization
@router.get("/specialization/{specialization}", response_model=list)
async def get_doctors_by_specialization(specialization: str):
    """Get all doctors by specialization"""
    try:
        query = "SELECT * FROM doctors WHERE specialization ILIKE %s ORDER BY id DESC"
        doctors = execute_query(query, (f"%{specialization}%",), fetch_all=True)
        return doctors if doctors else []
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# READ - Get available doctors
@router.get("/status/{status_filter}", response_model=list)
async def get_available_doctors(status_filter: str):
    """Get doctors by availability status"""
    try:
        query = "SELECT * FROM doctors WHERE availability_status = %s ORDER BY id DESC"
        doctors = execute_query(query, (status_filter,), fetch_all=True)
        return doctors if doctors else []
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# UPDATE - Update doctor
@router.put("/{doctor_id}", response_model=dict)
async def update_doctor(doctor_id: int, doctor: DoctorUpdate):
    """Update a doctor"""
    try:
        # Check if doctor exists
        check_query = "SELECT * FROM doctors WHERE id = %s"
        existing_doctor = execute_query(check_query, (doctor_id,), fetch_one=True, fetch_all=False)
        if not existing_doctor:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Doctor with ID {doctor_id} not found")
        
        # Build update query dynamically
        update_fields = []
        params = []
        doctor_dict = doctor.model_dump(exclude_unset=True)
        
        for field, value in doctor_dict.items():
            update_fields.append(f"{field} = %s")
            params.append(value)
        
        if not update_fields:
            return {"message": "No fields to update"}
        
        params.append(doctor_id)
        query = f"UPDATE doctors SET {', '.join(update_fields)}, updated_at = CURRENT_TIMESTAMP WHERE id = %s"
        
        execute_update(query, params)
        return {"message": "Doctor updated successfully"}
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))

# DELETE - Delete doctor
@router.delete("/{doctor_id}", response_model=dict)
async def delete_doctor(doctor_id: int):
    """Delete a doctor"""
    try:
        # Check if doctor exists
        check_query = "SELECT * FROM doctors WHERE id = %s"
        existing_doctor = execute_query(check_query, (doctor_id,), fetch_one=True, fetch_all=False)
        if not existing_doctor:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Doctor with ID {doctor_id} not found")
        
        query = "DELETE FROM doctors WHERE id = %s"
        execute_update(query, (doctor_id,))
        return {"message": "Doctor deleted successfully"}
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))
