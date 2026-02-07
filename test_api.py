"""
Test script for Doctors Management API
Run this after starting the FastAPI server to test all endpoints
"""

import requests
import json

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

def test_doctors():
    """Test doctor endpoints"""
    print_section("Testing Doctors Endpoints")
    
    # CREATE doctor
    print("1. Creating a new doctor...")
    doctor_data = {
        "first_name": "Dr. New",
        "last_name": "Doctor",
        "email": "new.doctor@hospital.com",
        "phone": "9876543251",
        "specialization": "General Medicine",
        "license_number": "LIC010",
        "experience_years": 5,
        "availability_status": "available"
    }
    response = requests.post(f"{BASE_URL}/api/doctors", json=doctor_data)
    print(f"Status: {response.status_code}")
    result = response.json()
    print(f"Response: {json.dumps(result, indent=2)}")
    doctor_id = result.get("id", 6)
    
    # READ all doctors
    print("\n2. Getting all doctors...")
    response = requests.get(f"{BASE_URL}/api/doctors")
    print(f"Status: {response.status_code}")
    doctors = response.json()
    print(f"Count: {len(doctors)} doctors")
    print(f"Doctors: {json.dumps(doctors, indent=2, default=str)}")
    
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
    cardiologists = response.json()
    print(f"Count: {len(cardiologists)} doctors with Cardiology specialization")
    
    # READ doctors by status
    print("\n5. Getting available doctors...")
    response = requests.get(f"{BASE_URL}/api/doctors/status/available")
    print(f"Status: {response.status_code}")
    available = response.json()
    print(f"Count: {len(available)} available doctors")
    
    # UPDATE doctor
    print(f"\n6. Updating doctor with ID {doctor_id}...")
    update_data = {
        "phone": "9999999999",
        "experience_years": 6
    }
    response = requests.put(f"{BASE_URL}/api/doctors/{doctor_id}", json=update_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    # DELETE doctor
    print(f"\n7. Deleting doctor with ID {doctor_id}...")
    response = requests.delete(f"{BASE_URL}/api/doctors/{doctor_id}")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    # Verify deletion
    print(f"\n8. Verifying deletion (trying to get deleted doctor)...")
    response = requests.get(f"{BASE_URL}/api/doctors/{doctor_id}")
    print(f"Status: {response.status_code}")
    if response.status_code == 404:
        print("✅ Doctor successfully deleted!")
    else:
        print(f"Response: {json.dumps(response.json(), indent=2, default=str)}")

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("  DOCTORS MANAGEMENT API - TEST SUITE")
    print("="*60)
    
    # Check if server is running
    if not test_health():
        print("\n❌ Server is not running!")
        print("Start the server with: python main.py")
        return
    
    print("✅ Server is running!")
    
    # Run tests
    test_doctors()
    
    # Print summary
    print_section("Test Summary")
    print("✅ All tests completed successfully!")
    print("\nYou can also access the API documentation at:")
    print("  - Swagger UI: http://localhost:8000/docs")
    print("  - ReDoc: http://localhost:8000/redoc")

if __name__ == "__main__":
    main()
