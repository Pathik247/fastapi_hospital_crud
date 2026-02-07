from fastapi import APIRouter, HTTPException, status
from schemas import MedicalRecordCreate, MedicalRecordUpdate, MedicalRecordResponse
from database import execute_query, execute_update, execute_update_return_id

router = APIRouter(prefix="/api/medical_records", tags=["Medical Records"])

# CREATE - Add a new medical record
@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_medical_record(record: MedicalRecordCreate):
    """Create a new medical record"""
    try:
        # Verify patient exists
        patient_query = "SELECT id FROM patients WHERE id = %s"
        if not execute_query(patient_query, (record.patient_id,), fetch_one=True, fetch_all=False):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Patient with ID {record.patient_id} not found")
        
        # Verify doctor exists
        doctor_query = "SELECT id FROM doctors WHERE id = %s"
        if not execute_query(doctor_query, (record.doctor_id,), fetch_one=True, fetch_all=False):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Doctor with ID {record.doctor_id} not found")
        
        query = """
        INSERT INTO medical_records (patient_id, doctor_id, appointment_id, diagnosis, treatment, medications, notes)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING id
        """
        record_id = execute_update_return_id(query, (
            record.patient_id,
            record.doctor_id,
            record.appointment_id,
            record.diagnosis,
            record.treatment,
            record.medications,
            record.notes
        ))
        return {"id": record_id, "message": "Medical record created successfully"}
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))

# READ - Get all medical records
@router.get("/", response_model=list)
async def get_all_medical_records():
    """Get all medical records"""
    try:
        query = "SELECT * FROM medical_records ORDER BY id DESC"
        records = execute_query(query, fetch_all=True)
        return records if records else []
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# READ - Get medical record by ID
@router.get("/{record_id}", response_model=dict)
async def get_medical_record(record_id: int):
    """Get a specific medical record by ID"""
    try:
        query = "SELECT * FROM medical_records WHERE id = %s"
        record = execute_query(query, (record_id,), fetch_one=True, fetch_all=False)
        if not record:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Medical record with ID {record_id} not found")
        return record
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# READ - Get medical records by patient
@router.get("/patient/{patient_id}", response_model=list)
async def get_medical_records_by_patient(patient_id: int):
    """Get all medical records for a specific patient"""
    try:
        # Check patient exists
        patient_query = "SELECT id FROM patients WHERE id = %s"
        if not execute_query(patient_query, (patient_id,), fetch_one=True, fetch_all=False):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Patient with ID {patient_id} not found")
        
        query = "SELECT * FROM medical_records WHERE patient_id = %s ORDER BY id DESC"
        records = execute_query(query, (patient_id,), fetch_all=True)
        return records if records else []
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# READ - Get medical records by doctor
@router.get("/doctor/{doctor_id}", response_model=list)
async def get_medical_records_by_doctor(doctor_id: int):
    """Get all medical records created by a specific doctor"""
    try:
        # Check doctor exists
        doctor_query = "SELECT id FROM doctors WHERE id = %s"
        if not execute_query(doctor_query, (doctor_id,), fetch_one=True, fetch_all=False):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Doctor with ID {doctor_id} not found")
        
        query = "SELECT * FROM medical_records WHERE doctor_id = %s ORDER BY id DESC"
        records = execute_query(query, (doctor_id,), fetch_all=True)
        return records if records else []
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# UPDATE - Update medical record
@router.put("/{record_id}", response_model=dict)
async def update_medical_record(record_id: int, record: MedicalRecordUpdate):
    """Update a medical record"""
    try:
        # Check if record exists
        check_query = "SELECT * FROM medical_records WHERE id = %s"
        existing_record = execute_query(check_query, (record_id,), fetch_one=True, fetch_all=False)
        if not existing_record:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Medical record with ID {record_id} not found")
        
        # Build update query dynamically
        update_fields = []
        params = []
        record_dict = record.model_dump(exclude_unset=True)
        
        for field, value in record_dict.items():
            update_fields.append(f"{field} = %s")
            params.append(value)
        
        if not update_fields:
            return {"message": "No fields to update"}
        
        params.append(record_id)
        query = f"UPDATE medical_records SET {', '.join(update_fields)}, updated_at = CURRENT_TIMESTAMP WHERE id = %s"
        
        execute_update(query, params)
        return {"message": "Medical record updated successfully"}
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))

# DELETE - Delete medical record
@router.delete("/{record_id}", response_model=dict)
async def delete_medical_record(record_id: int):
    """Delete a medical record"""
    try:
        # Check if record exists
        check_query = "SELECT * FROM medical_records WHERE id = %s"
        existing_record = execute_query(check_query, (record_id,), fetch_one=True, fetch_all=False)
        if not existing_record:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Medical record with ID {record_id} not found")
        
        query = "DELETE FROM medical_records WHERE id = %s"
        execute_update(query, (record_id,))
        return {"message": "Medical record deleted successfully"}
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))
