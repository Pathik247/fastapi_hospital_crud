from fastapi import APIRouter, HTTPException, status
from schemas import PatientCreate, PatientUpdate, PatientResponse
from database import execute_query, execute_update, execute_update_return_id

router = APIRouter(prefix="/api/patients", tags=["Patients"])

# CREATE - Add a new patient
@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_patient(patient: PatientCreate):
    """Create a new patient"""
    try:
        query = """
        INSERT INTO patients (first_name, last_name, email, phone, date_of_birth, gender, address, city, state, postal_code)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING id
        """
        patient_id = execute_update_return_id(query, (
            patient.first_name,
            patient.last_name,
            patient.email,
            patient.phone,
            patient.date_of_birth,
            patient.gender,
            patient.address,
            patient.city,
            patient.state,
            patient.postal_code
        ))
        return {"id": patient_id, "message": "Patient created successfully"}
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))

# READ - Get all patients
@router.get("/", response_model=list)
async def get_all_patients():
    """Get all patients"""
    try:
        query = "SELECT * FROM patients ORDER BY id DESC"
        patients = execute_query(query, fetch_all=True)
        return patients if patients else []
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# READ - Get patient by ID
@router.get("/{patient_id}", response_model=dict)
async def get_patient(patient_id: int):
    """Get a specific patient by ID"""
    try:
        query = "SELECT * FROM patients WHERE id = %s"
        patient = execute_query(query, (patient_id,), fetch_one=True, fetch_all=False)
        if not patient:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Patient with ID {patient_id} not found")
        return patient
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# UPDATE - Update patient
@router.put("/{patient_id}", response_model=dict)
async def update_patient(patient_id: int, patient: PatientUpdate):
    """Update a patient"""
    try:
        # Check if patient exists
        check_query = "SELECT * FROM patients WHERE id = %s"
        existing_patient = execute_query(check_query, (patient_id,), fetch_one=True, fetch_all=False)
        if not existing_patient:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Patient with ID {patient_id} not found")
        
        # Build update query dynamically
        update_fields = []
        params = []
        patient_dict = patient.model_dump(exclude_unset=True)
        
        for field, value in patient_dict.items():
            update_fields.append(f"{field} = %s")
            params.append(value)
        
        if not update_fields:
            return {"message": "No fields to update"}
        
        params.append(patient_id)
        query = f"UPDATE patients SET {', '.join(update_fields)}, updated_at = CURRENT_TIMESTAMP WHERE id = %s"
        
        execute_update(query, params)
        return {"message": "Patient updated successfully"}
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))

# DELETE - Delete patient
@router.delete("/{patient_id}", response_model=dict)
async def delete_patient(patient_id: int):
    """Delete a patient"""
    try:
        # Check if patient exists
        check_query = "SELECT * FROM patients WHERE id = %s"
        existing_patient = execute_query(check_query, (patient_id,), fetch_one=True, fetch_all=False)
        if not existing_patient:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Patient with ID {patient_id} not found")
        
        query = "DELETE FROM patients WHERE id = %s"
        execute_update(query, (patient_id,))
        return {"message": "Patient deleted successfully"}
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))
