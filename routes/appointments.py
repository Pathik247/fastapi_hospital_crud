from fastapi import APIRouter, HTTPException, status
from schemas import AppointmentCreate, AppointmentUpdate, AppointmentResponse
from database import execute_query, execute_update, execute_update_return_id

router = APIRouter(prefix="/api/appointments", tags=["Appointments"])

# CREATE - Add a new appointment
@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_appointment(appointment: AppointmentCreate):
    """Create a new appointment"""
    try:
        # Verify patient exists
        patient_query = "SELECT id FROM patients WHERE id = %s"
        if not execute_query(patient_query, (appointment.patient_id,), fetch_one=True, fetch_all=False):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Patient with ID {appointment.patient_id} not found")
        
        # Verify doctor exists
        doctor_query = "SELECT id FROM doctors WHERE id = %s"
        if not execute_query(doctor_query, (appointment.doctor_id,), fetch_one=True, fetch_all=False):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Doctor with ID {appointment.doctor_id} not found")
        
        query = """
        INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, notes)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING id
        """
        appointment_id = execute_update_return_id(query, (
            appointment.patient_id,
            appointment.doctor_id,
            appointment.appointment_date,
            appointment.appointment_time,
            appointment.notes
        ))
        return {"id": appointment_id, "message": "Appointment created successfully"}
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))

# READ - Get all appointments
@router.get("/", response_model=list)
async def get_all_appointments():
    """Get all appointments"""
    try:
        query = "SELECT * FROM appointments ORDER BY appointment_date, appointment_time"
        appointments = execute_query(query, fetch_all=True)
        return appointments if appointments else []
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# READ - Get appointment by ID
@router.get("/{appointment_id}", response_model=dict)
async def get_appointment(appointment_id: int):
    """Get a specific appointment by ID"""
    try:
        query = "SELECT * FROM appointments WHERE id = %s"
        appointment = execute_query(query, (appointment_id,), fetch_one=True, fetch_all=False)
        if not appointment:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Appointment with ID {appointment_id} not found")
        return appointment
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# READ - Get appointments by patient
@router.get("/patient/{patient_id}", response_model=list)
async def get_appointments_by_patient(patient_id: int):
    """Get all appointments for a specific patient"""
    try:
        # Check patient exists
        patient_query = "SELECT id FROM patients WHERE id = %s"
        if not execute_query(patient_query, (patient_id,), fetch_one=True, fetch_all=False):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Patient with ID {patient_id} not found")
        
        query = "SELECT * FROM appointments WHERE patient_id = %s ORDER BY appointment_date, appointment_time"
        appointments = execute_query(query, (patient_id,), fetch_all=True)
        return appointments if appointments else []
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# READ - Get appointments by doctor
@router.get("/doctor/{doctor_id}", response_model=list)
async def get_appointments_by_doctor(doctor_id: int):
    """Get all appointments for a specific doctor"""
    try:
        # Check doctor exists
        doctor_query = "SELECT id FROM doctors WHERE id = %s"
        if not execute_query(doctor_query, (doctor_id,), fetch_one=True, fetch_all=False):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Doctor with ID {doctor_id} not found")
        
        query = "SELECT * FROM appointments WHERE doctor_id = %s ORDER BY appointment_date, appointment_time"
        appointments = execute_query(query, (doctor_id,), fetch_all=True)
        return appointments if appointments else []
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# UPDATE - Update appointment
@router.put("/{appointment_id}", response_model=dict)
async def update_appointment(appointment_id: int, appointment: AppointmentUpdate):
    """Update an appointment"""
    try:
        # Check if appointment exists
        check_query = "SELECT * FROM appointments WHERE id = %s"
        existing_appointment = execute_query(check_query, (appointment_id,), fetch_one=True, fetch_all=False)
        if not existing_appointment:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Appointment with ID {appointment_id} not found")
        
        # Build update query dynamically
        update_fields = []
        params = []
        appointment_dict = appointment.model_dump(exclude_unset=True)
        
        for field, value in appointment_dict.items():
            update_fields.append(f"{field} = %s")
            params.append(value)
        
        if not update_fields:
            return {"message": "No fields to update"}
        
        params.append(appointment_id)
        query = f"UPDATE appointments SET {', '.join(update_fields)}, updated_at = CURRENT_TIMESTAMP WHERE id = %s"
        
        execute_update(query, params)
        return {"message": "Appointment updated successfully"}
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))

# DELETE - Delete appointment
@router.delete("/{appointment_id}", response_model=dict)
async def delete_appointment(appointment_id: int):
    """Delete an appointment"""
    try:
        # Check if appointment exists
        check_query = "SELECT * FROM appointments WHERE id = %s"
        existing_appointment = execute_query(check_query, (appointment_id,), fetch_one=True, fetch_all=False)
        if not existing_appointment:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Appointment with ID {appointment_id} not found")
        
        query = "DELETE FROM appointments WHERE id = %s"
        execute_update(query, (appointment_id,))
        return {"message": "Appointment deleted successfully"}
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))
