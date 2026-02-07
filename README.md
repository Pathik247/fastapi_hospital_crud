# Doctors Management API - FastAPI with PostgreSQL

A simple CRUD (Create, Read, Update, Delete) API for managing doctor information using FastAPI and PostgreSQL without using any ORM.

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
    └── doctors.py         # Doctor endpoints (CRUD)
```

## Features

- **Doctors Management**: Create, read, update, and delete doctor records
- **Filter by Specialization**: Search doctors by their specialization
- **Filter by Status**: Get doctors by availability status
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
- Download from https://www.postgresql.org/download/windows/
- Run the installer and follow the setup wizard
- Note the password set for the `postgres` user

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

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Database Connection

1. Copy `.env.example` to `.env`:
```bash
# On Windows:
copy .env.example .env

# On Linux/macOS:
cp .env.example .env
```

2. Edit `.env` with your PostgreSQL credentials:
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

#### Load the Schema:

**On Windows:**
```bash
psql -U postgres -d hospital_db -f schema.sql
```

**On Linux/macOS:**
```bash
sudo -u postgres psql -d hospital_db -f schema.sql
```

#### Verify Installation:
```sql
\c hospital_db
SELECT * FROM doctors;
```

You should see 5 sample doctors loaded.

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
```

## API Documentation

Once the server is running, access the API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## API Endpoints

### Doctors

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/doctors` | Create a new doctor |
| GET | `/api/doctors` | Get all doctors |
| GET | `/api/doctors/{doctor_id}` | Get doctor by ID |
| GET | `/api/doctors/specialization/{specialization}` | Get doctors by specialization |
| GET | `/api/doctors/status/{status}` | Get doctors by availability status |
| PUT | `/api/doctors/{doctor_id}` | Update doctor |
| DELETE | `/api/doctors/{doctor_id}` | Delete doctor |

## Example API Requests

### Create a Doctor
```bash
curl -X POST "http://localhost:8000/api/doctors" \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Dr. Michael",
    "last_name": "Lee",
    "email": "michael.lee@hospital.com",
    "phone": "9876543220",
    "specialization": "Neurology",
    "license_number": "LIC006",
    "experience_years": 15,
    "availability_status": "available"
  }'
```

### Get All Doctors
```bash
curl -X GET "http://localhost:8000/api/doctors"
```

### Get Doctor by ID
```bash
curl -X GET "http://localhost:8000/api/doctors/1"
```

### Get Doctors by Specialization
```bash
curl -X GET "http://localhost:8000/api/doctors/specialization/Cardiology"
```

### Get Available Doctors
```bash
curl -X GET "http://localhost:8000/api/doctors/status/available"
```

### Update a Doctor
```bash
curl -X PUT "http://localhost:8000/api/doctors/1" \
  -H "Content-Type: application/json" \
  -d '{
    "phone": "9999999999",
    "experience_years": 11
  }'
```

### Delete a Doctor
```bash
curl -X DELETE "http://localhost:8000/api/doctors/1"
```

## Database Schema

### Doctors Table

```sql
CREATE TABLE doctors (
    id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15),
    specialization VARCHAR(100) NOT NULL,
    license_number VARCHAR(50) UNIQUE NOT NULL,
    experience_years INTEGER,
    availability_status VARCHAR(20) DEFAULT 'available',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Columns:**
- `id`: Unique identifier
- `first_name`: Doctor's first name
- `last_name`: Doctor's last name
- `email`: Unique email address
- `phone`: Contact phone number
- `specialization`: Medical specialization (e.g., Cardiology)
- `license_number`: Unique medical license number
- `experience_years`: Years of experience
- `availability_status`: Current availability (available/unavailable)
- `created_at`: Record creation timestamp
- `updated_at`: Last update timestamp

## Sample Data

5 sample doctors are automatically inserted:
1. Dr. Sarah Williams - Cardiology (LIC001)
2. Dr. Robert Brown - Orthopedics (LIC002)
3. Dr. Emily Davis - Pediatrics (LIC003)
4. Dr. James Miller - Neurology (LIC004)
5. Dr. Lisa Anderson - Dermatology (LIC005)

## Troubleshooting

### Connection Error: "could not connect to server"
- Ensure PostgreSQL is running
- Check if DATABASE_HOST and DATABASE_PORT are correct
- Verify the database exists

### "database hospital_db does not exist"
- Run the database creation command again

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
git commit -m "Initial commit: Doctors Management CRUD API"
```

2. **Create .gitignore** (if not exists):
```bash
echo "venv/" > .gitignore
echo ".env" >> .gitignore
echo "__pycache__/" >> .gitignore
echo "*.pyc" >> .gitignore
```

3. **Push to GitHub**:
```bash
git remote add origin https://github.com/your-username/fastapi_hospital_crud.git
git branch -M main
git push -u origin main
```

## Team Collaboration

### For team members:

1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate virtual environment
4. Install dependencies: `pip install -r requirements.txt`
5. Copy .env.example to .env and configure
6. Setup PostgreSQL database (follow steps 1, 6 above)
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
