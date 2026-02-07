# Hospital CRUD API - FastAPI with PostgreSQL

A comprehensive CRUD (Create, Read, Update, Delete) API for managing hospital data using FastAPI and PostgreSQL without using any ORM.

## Project Structure

```
fastapi_hospital_crud/
├── main.py                  # Main FastAPI application
├── config.py               # Configuration settings
├── database.py             # Database connection utilities
├── schemas.py              # Pydantic models for request/response validation
├── schema.sql              # SQL schema file for database setup
├── requirements.txt        # Python dependencies
├── .env.example           # Example environment variables
└── routes/
    ├── __init__.py
    ├── patients.py         # Patient endpoints (CRUD)
    ├── doctors.py          # Doctor endpoints (CRUD)
    ├── appointments.py     # Appointment endpoints (CRUD)
    ├── departments.py      # Department endpoints (CRUD)
    └── medical_records.py  # Medical records endpoints (CRUD)
```

## Features

- **Patients Management**: Create, read, update, and delete patient records
- **Doctors Management**: Manage doctor profiles with specializations
- **Appointments**: Schedule and manage patient appointments with doctors
- **Departments**: Organize doctors into hospital departments
- **Medical Records**: Maintain detailed medical records for patients
- **No ORM**: Pure SQL queries for complete control
- **CORS Support**: Enable cross-origin requests
- **Interactive API Documentation**: Built-in Swagger UI and ReDoc

## Prerequisites

- Python 3.8 or higher
- PostgreSQL 12 or higher
- pip (Python package manager)

## Installation & Setup

### Step 1: Install PostgreSQL

**Windows:**
- Download PostgreSQL from https://www.postgresql.org/download/windows/
- Run the installer and follow the setup wizard
- Remember the password you set for the `postgres` user
- PostgreSQL will be installed and running by default

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install postgresql postgresql-contrib
```

**macOS:**
```bash
brew install postgresql
brew services start postgresql
```

### Step 2: Clone/Download the Project

```bash
# Clone the repository (if using Git)
git clone <repository-url>
cd fastapi_hospital_crud

# Or simply navigate to the project directory
cd c:\Users\91953\Desktop\fastapi_hospital_crud
```

### Step 3: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On Linux/macOS:
source venv/bin/activate
```

### Step 4: Install Required Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Database Connection

1. Copy the `.env.example` file to `.env`:
```bash
# On Windows:
copy .env.example .env

# On Linux/macOS:
cp .env.example .env
```

2. Edit the `.env` file with your PostgreSQL credentials:
```env
DATABASE_HOST=localhost
DATABASE_PORT=5432
DATABASE_NAME=hospital_db
DATABASE_USER=postgres
DATABASE_PASSWORD=your_postgres_password
```

### Step 6: Create Database and Load Schema

#### Open PostgreSQL Command Line:

**Windows:**
- Press `Win + R`, type `cmd`, and press Enter
- Run: `psql -U postgres`

**Linux/macOS:**
```bash
sudo -u postgres psql
```

#### Create Database:
```sql
CREATE DATABASE hospital_db;
```

#### Connect to Database:
```sql
\c hospital_db
```

#### Load the Schema:

**Method 1: Using psql (Recommended)**

On Windows:
```bash
psql -U postgres -d hospital_db -f schema.sql
```

On Linux/macOS:
```bash
sudo -u postgres psql -d hospital_db -f schema.sql
```

**Method 2: Copy-Paste SQL**

Open the `schema.sql` file, copy all the SQL code, and paste it into the PostgreSQL terminal

#### Verify Installation:
```sql
\dt  # List all tables
SELECT * FROM patients;
```

You should see the sample data loaded.

### Step 7: Run the Application

```bash
# Make sure virtual environment is activated
python main.py

# Or using uvicorn directly
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started server process [xxxx]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

## API Documentation

Once the server is running, access the API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## API Endpoints

### Patients

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/patients` | Create a new patient |
| GET | `/api/patients` | Get all patients |
| GET | `/api/patients/{patient_id}` | Get patient by ID |
| PUT | `/api/patients/{patient_id}` | Update patient |
| DELETE | `/api/patients/{patient_id}` | Delete patient |

### Doctors

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/doctors` | Create a new doctor |
| GET | `/api/doctors` | Get all doctors |
| GET | `/api/doctors/{doctor_id}` | Get doctor by ID |
| GET | `/api/doctors/specialization/{specialization}` | Get doctors by specialization |
| PUT | `/api/doctors/{doctor_id}` | Update doctor |
| DELETE | `/api/doctors/{doctor_id}` | Delete doctor |

### Appointments

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/appointments` | Create a new appointment |
| GET | `/api/appointments` | Get all appointments |
| GET | `/api/appointments/{appointment_id}` | Get appointment by ID |
| GET | `/api/appointments/patient/{patient_id}` | Get appointments by patient |
| GET | `/api/appointments/doctor/{doctor_id}` | Get appointments by doctor |
| PUT | `/api/appointments/{appointment_id}` | Update appointment |
| DELETE | `/api/appointments/{appointment_id}` | Delete appointment |

### Departments

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/departments` | Create a new department |
| GET | `/api/departments` | Get all departments |
| GET | `/api/departments/{department_id}` | Get department by ID |
| PUT | `/api/departments/{department_id}` | Update department |
| DELETE | `/api/departments/{department_id}` | Delete department |

### Medical Records

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/medical_records` | Create a new medical record |
| GET | `/api/medical_records` | Get all medical records |
| GET | `/api/medical_records/{record_id}` | Get record by ID |
| GET | `/api/medical_records/patient/{patient_id}` | Get records by patient |
| GET | `/api/medical_records/doctor/{doctor_id}` | Get records by doctor |
| PUT | `/api/medical_records/{record_id}` | Update medical record |
| DELETE | `/api/medical_records/{record_id}` | Delete medical record |

## Example API Requests

### Create a Patient
```bash
curl -X POST "http://localhost:8000/api/patients" \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Alex",
    "last_name": "Kumar",
    "email": "alex.kumar@email.com",
    "phone": "9876543220",
    "date_of_birth": "1988-03-14",
    "gender": "Male",
    "address": "321 Elm St",
    "city": "Boston",
    "state": "MA",
    "postal_code": "02101"
  }'
```

### Get All Patients
```bash
curl -X GET "http://localhost:8000/api/patients"
```

### Update a Patient
```bash
curl -X PUT "http://localhost:8000/api/patients/1" \
  -H "Content-Type: application/json" \
  -d '{
    "phone": "9876543225"
  }'
```

### Create an Appointment
```bash
curl -X POST "http://localhost:8000/api/appointments" \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": 1,
    "doctor_id": 1,
    "appointment_date": "2026-02-15",
    "appointment_time": "10:30:00",
    "notes": "Regular checkup"
  }'
```

### Create a Medical Record
```bash
curl -X POST "http://localhost:8000/api/medical_records" \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": 1,
    "doctor_id": 1,
    "diagnosis": "High blood pressure",
    "treatment": "Prescribed medication",
    "medications": "Lisinopril 10mg",
    "notes": "Follow-up after 2 weeks"
  }'
```

## Database Schema

### Tables

1. **patients**: Stores patient information
   - id, first_name, last_name, email, phone, date_of_birth, gender, address, city, state, postal_code, created_at, updated_at

2. **doctors**: Stores doctor information
   - id, first_name, last_name, email, phone, specialization, license_number, available_from, available_to, created_at, updated_at

3. **appointments**: Stores appointment bookings
   - id, patient_id, doctor_id, appointment_date, appointment_time, status, notes, created_at, updated_at

4. **departments**: Stores hospital departments
   - id, name, description, phone, created_at, updated_at

5. **medical_records**: Stores medical records
   - id, patient_id, doctor_id, appointment_id, diagnosis, treatment, medications, notes, created_at, updated_at

## Troubleshooting

### Connection Error: "could not connect to server"
- Ensure PostgreSQL is running
- Check if DATABASE_HOST and DATABASE_PORT are correct
- Verify the database exists

### "database hospital_db does not exist"
- Run the database creation command again
- Check the CREATE DATABASE statement in SQL file

### ModuleNotFoundError: No module named 'psycopg2'
- Ensure virtual environment is activated
- Run: `pip install -r requirements.txt`

### Port 8000 already in use
- Change the port: `uvicorn main:app --reload --port 8001`

## Sharing on GitHub

1. **Initialize Git** (if not already done):
```bash
git init
git add .
git commit -m "Initial commit: Hospital CRUD API"
```

2. **Create .gitignore** (if not exists):
```bash
echo "venv/" > .gitignore
echo ".env" >> .gitignore
echo "__pycache__/" >> .gitignore
echo ".DS_Store" >> .gitignore
echo "*.pyc" >> .gitignore
```

3. **Push to GitHub**:
```bash
git remote add origin https://github.com/your-username/fastapi_hospital_crud.git
git branch -M main
git push -u origin main
```

## Team Collaboration

### Setting up for team members:

1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate virtual environment
4. Install dependencies: `pip install -r requirements.txt`
5. Copy .env.example to .env and configure
6. Setup PostgreSQL database (follow steps 1 & 6 above)
7. Run the application: `python main.py`

## Technologies Used

- **FastAPI**: Modern, fast web framework for Python
- **Uvicorn**: ASGI web server
- **PostgreSQL**: Relational database
- **psycopg2**: PostgreSQL adapter for Python
- **Pydantic**: Data validation using Python type annotations

## License

This project is open source and available for educational purposes.

## Support

If you encounter any issues:
1. Check the Troubleshooting section
2. Verify all prerequisites are installed
3. Ensure PostgreSQL is running
4. Check that .env file has correct credentials

Happy coding! 🚀
