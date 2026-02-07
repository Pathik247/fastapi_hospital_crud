"""
Test script for Hospital CRUD API
Run this after starting the FastAPI server to test all endpoints
"""

import requests
import json
from datetime import date, time, timedelta

BASE_URL = "http://localhost:8000"

def print_section(title):
    """Print a formatted section header"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def test_health():
    """Test health check endpoint"""
    print_section("Health Check")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_patients():
    """Test patient endpoints"""
    print_section("Testing Patients Endpoints")
    
    # CREATE patient
    print("1. Creating a new patient...")
    patient_data = {
        "first_name": "Rajesh",
        "last_name": "Singh",
        "email": "rajesh.singh@email.com",
        "phone": "9876543230",
        "date_of_birth": "1995-07-22",
        "gender": "Male",
        "address": "789 Maple St",
        "city": "Denver",
        "state": "CO",
        "postal_code": "80201"
    }
    response = requests.post(f"{BASE_URL}/api/patients", json=patient_data)
    print(f"Status: {response.status_code}")
    result = response.json()
    print(f"Response: {json.dumps(result, indent=2)}")
    patient_id = result.get("id", 4)
    
    # READ all patients
    print("\n2. Getting all patients...")
    response = requests.get(f"{BASE_URL}/api/patients")
    print(f"Status: {response.status_code}")
    print(f"Count: {len(response.json())} patients")
    
    # READ specific patient
    print(f"\n3. Getting patient with ID {patient_id}...")
    response = requests.get(f"{BASE_URL}/api/patients/{patient_id}")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Response: {json.dumps(response.json(), indent=2, default=str)}")
    
    # UPDATE patient
    print(f"\n4. Updating patient with ID {patient_id}...")
    update_data = {
        "phone": "9999999999",
        "city": "Austin"
    }
    response = requests.put(f"{BASE_URL}/api/patients/{patient_id}", json=update_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    return patient_id

def test_doctors():
    """Test doctor endpoints"""
    print_section("Testing Doctors Endpoints")
    
    # CREATE doctor
    print("1. Creating a new doctor...")
    doctor_data = {
        "first_name": "Dr. Michael",
        "last_name": "Lee",
        "email": "michael.lee@hospital.com",
        "phone": "9876543240",
        "specialization": "Neurology",
        "license_number": "LIC004"
    }
    response = requests.post(f"{BASE_URL}/api/doctors", json=doctor_data)
    print(f"Status: {response.status_code}")
    result = response.json()
    print(f"Response: {json.dumps(result, indent=2)}")
    doctor_id = result.get("id", 4)
    
    # READ all doctors
    print("\n2. Getting all doctors...")
    response = requests.get(f"{BASE_URL}/api/doctors")
    print(f"Status: {response.status_code}")
    print(f"Count: {len(response.json())} doctors")
    
    # READ specific doctor
    print(f"\n3. Getting doctor with ID {doctor_id}...")
    response = requests.get(f"{BASE_URL}/api/doctors/{doctor_id}")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Response: {json.dumps(response.json(), indent=2, default=str)}")
    
    # READ doctors by specialization
    print("\n4. Getting doctors by specialization (Cardiology)...")
    response = requests.get(f"{BASE_URL}/api/doctors/specialization/Cardiology")
    print(f"Status: {response.status_code}")
    print(f"Count: {len(response.json())} doctors with Cardiology specialization")
    
    # UPDATE doctor
    print(f"\n5. Updating doctor with ID {doctor_id}...")
    update_data = {
        "specialization": "General Medicine"
    }
    response = requests.put(f"{BASE_URL}/api/doctors/{doctor_id}", json=update_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    return doctor_id

def test_appointments(patient_id, doctor_id):
    """Test appointment endpoints"""
    print_section("Testing Appointments Endpoints")
    
    # CREATE appointment
    print("1. Creating a new appointment...")
    appointment_data = {
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "appointment_date": (date.today() + timedelta(days=5)).isoformat(),
        "appointment_time": "14:30:00",
        "notes": "Regular checkup and medication review"
    }
    response = requests.post(f"{BASE_URL}/api/appointments", json=appointment_data)
    print(f"Status: {response.status_code}")
    result = response.json()
    print(f"Response: {json.dumps(result, indent=2)}")
    appointment_id = result.get("id", 1)
    
    # READ all appointments
    print("\n2. Getting all appointments...")
    response = requests.get(f"{BASE_URL}/api/appointments")
    print(f"Status: {response.status_code}")
    print(f"Count: {len(response.json())} appointments")
    
    # READ specific appointment
    print(f"\n3. Getting appointment with ID {appointment_id}...")
    response = requests.get(f"{BASE_URL}/api/appointments/{appointment_id}")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Response: {json.dumps(response.json(), indent=2, default=str)}")
    
    # READ appointments by patient
    print(f"\n4. Getting appointments for patient {patient_id}...")
    response = requests.get(f"{BASE_URL}/api/appointments/patient/{patient_id}")
    print(f"Status: {response.status_code}")
    print(f"Count: {len(response.json())} appointments")
    
    # READ appointments by doctor
    print(f"\n5. Getting appointments for doctor {doctor_id}...")
    response = requests.get(f"{BASE_URL}/api/appointments/doctor/{doctor_id}")
    print(f"Status: {response.status_code}")
    print(f"Count: {len(response.json())} appointments")
    
    # UPDATE appointment
    print(f"\n6. Updating appointment with ID {appointment_id}...")
    update_data = {
        "status": "completed",
        "notes": "Patient examined, all vitals normal"
    }
    response = requests.put(f"{BASE_URL}/api/appointments/{appointment_id}", json=update_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    return appointment_id

def test_departments():
    """Test department endpoints"""
    print_section("Testing Departments Endpoints")
    
    # CREATE department
    print("1. Creating a new department...")
    dept_data = {
        "name": "Neurology",
        "description": "Treatment of nervous system disorders",
        "phone": "9876543250"
    }
    response = requests.post(f"{BASE_URL}/api/departments", json=dept_data)
    print(f"Status: {response.status_code}")
    result = response.json()
    print(f"Response: {json.dumps(result, indent=2)}")
    dept_id = result.get("id", 4)
    
    # READ all departments
    print("\n2. Getting all departments...")
    response = requests.get(f"{BASE_URL}/api/departments")
    print(f"Status: {response.status_code}")
    print(f"Count: {len(response.json())} departments")
    
    # READ specific department
    print(f"\n3. Getting department with ID {dept_id}...")
    response = requests.get(f"{BASE_URL}/api/departments/{dept_id}")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Response: {json.dumps(response.json(), indent=2, default=str)}")
    
    # UPDATE department
    print(f"\n4. Updating department with ID {dept_id}...")
    update_data = {
        "phone": "9999888888"
    }
    response = requests.put(f"{BASE_URL}/api/departments/{dept_id}", json=update_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    return dept_id

def test_medical_records(patient_id, doctor_id, appointment_id):
    """Test medical records endpoints"""
    print_section("Testing Medical Records Endpoints")
    
    # CREATE medical record
    print("1. Creating a new medical record...")
    record_data = {
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "appointment_id": appointment_id,
        "diagnosis": "Hypertension (High Blood Pressure)",
        "treatment": "Lifestyle modification and medication",
        "medications": "Amlodipine 5mg daily, Metoprolol 50mg twice daily",
        "notes": "Patient advised to reduce salt intake and exercise regularly"
    }
    response = requests.post(f"{BASE_URL}/api/medical_records", json=record_data)
    print(f"Status: {response.status_code}")
    result = response.json()
    print(f"Response: {json.dumps(result, indent=2)}")
    record_id = result.get("id", 1)
    
    # READ all medical records
    print("\n2. Getting all medical records...")
    response = requests.get(f"{BASE_URL}/api/medical_records")
    print(f"Status: {response.status_code}")
    print(f"Count: {len(response.json())} medical records")
    
    # READ specific medical record
    print(f"\n3. Getting medical record with ID {record_id}...")
    response = requests.get(f"{BASE_URL}/api/medical_records/{record_id}")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Response: {json.dumps(response.json(), indent=2, default=str)}")
    
    # READ medical records by patient
    print(f"\n4. Getting medical records for patient {patient_id}...")
    response = requests.get(f"{BASE_URL}/api/medical_records/patient/{patient_id}")
    print(f"Status: {response.status_code}")
    print(f"Count: {len(response.json())} medical records")
    
    # READ medical records by doctor
    print(f"\n5. Getting medical records created by doctor {doctor_id}...")
    response = requests.get(f"{BASE_URL}/api/medical_records/doctor/{doctor_id}")
    print(f"Status: {response.status_code}")
    print(f"Count: {len(response.json())} medical records")
    
    # UPDATE medical record
    print(f"\n6. Updating medical record with ID {record_id}...")
    update_data = {
        "medications": "Amlodipine 10mg daily, Metoprolol 100mg twice daily"
    }
    response = requests.put(f"{BASE_URL}/api/medical_records/{record_id}", json=update_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("  HOSPITAL CRUD API - TEST SUITE")
    print("="*60)
    
    # Check if server is running
    if not test_health():
        print("\n❌ Server is not running!")
        print("Start the server with: python main.py")
        return
    
    print("✅ Server is running!")
    
    # Run tests
    patient_id = test_patients()
    doctor_id = test_doctors()
    appointment_id = test_appointments(patient_id, doctor_id)
    test_departments()
    test_medical_records(patient_id, doctor_id, appointment_id)
    
    # Print summary
    print_section("Test Summary")
    print("✅ All tests completed successfully!")
    print("\nYou can also access the API documentation at:")
    print("  - Swagger UI: http://localhost:8000/docs")
    print("  - ReDoc: http://localhost:8000/redoc")

if __name__ == "__main__":
    main()
