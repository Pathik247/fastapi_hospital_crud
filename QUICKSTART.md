# Quick Start Guide - Doctors Management API

## For Windows Users

### 1. Install PostgreSQL
- Download from: https://www.postgresql.org/download/windows/
- During installation, note the password you set for `postgres` user

### 2. Open PowerShell or Command Prompt
```bash
cd c:\Users\91953\Desktop\fastapi_hospital_crud
```

### 3. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Setup Database
Open PostgreSQL Command Line Utility:
```bash
psql -U postgres
```

Run these commands:
```sql
CREATE DATABASE hospital_db;
\c hospital_db
```

Then exit (`\q`) and run:
```bash
psql -U postgres -d hospital_db -f schema.sql
```

### 6. Create .env File
Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```

Edit `.env` and set your PostgreSQL password if different from default.

### 7. Run the Application
```bash
python main.py
```

The API will be available at: http://localhost:8000

### 8. Access API Documentation
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## For Linux/macOS Users

### 1. Install PostgreSQL
**macOS:**
```bash
brew install postgresql
brew services start postgresql
```

**Linux (Ubuntu):**
```bash
sudo apt-get update
sudo apt-get install postgresql postgresql-contrib
sudo service postgresql start
```

### 2. Navigate to Project
```bash
cd ~/path/to/fastapi_hospital_crud
```

### 3. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Setup Database
```bash
sudo -u postgres psql
```

Run:
```sql
CREATE DATABASE hospital_db;
\q
```

Then:
```bash
sudo -u postgres psql hospital_db < schema.sql
```

### 6. Create .env File
```bash
cp .env.example .env
```

Edit `.env` if needed.

### 7. Run the Application
```bash
python main.py
```

---

## Testing the API

Use Swagger UI at http://localhost:8000/docs to test all endpoints interactively.

Or use curl:

### Create Doctor
```bash
curl -X POST "http://localhost:8000/api/doctors" \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Dr. Test",
    "last_name": "User",
    "email": "test.doctor@hospital.com",
    "phone": "9876543250",
    "specialization": "General Medicine",
    "license_number": "LIC999",
    "experience_years": 5
  }'
```

### Get All Doctors
```bash
curl http://localhost:8000/api/doctors
```

### Get Specific Doctor
```bash
curl http://localhost:8000/api/doctors/1
```

### Get by Specialization
```bash
curl http://localhost:8000/api/doctors/specialization/Cardiology
```

### Get by Status
```bash
curl http://localhost:8000/api/doctors/status/available
```

### Update Doctor
```bash
curl -X PUT "http://localhost:8000/api/doctors/1" \
  -H "Content-Type: application/json" \
  -d '{
    "phone": "9999999999",
    "experience_years": 6
  }'
```

### Delete Doctor
```bash
curl -X DELETE "http://localhost:8000/api/doctors/1"
```

---

## Pushing to GitHub

```bash
git init
git add .
git commit -m "Initial: Doctors Management CRUD API with FastAPI and PostgreSQL"
git remote add origin https://github.com/YOUR_USERNAME/fastapi_hospital_crud.git
git branch -M main
git push -u origin main
```

---

## Troubleshooting

**Q: "Could not connect to server"**
- A: Make sure PostgreSQL is running

**Q: "database hospital_db does not exist"**
- A: Run the database setup commands again

**Q: "ModuleNotFoundError: No module named 'psycopg2'"**
- A: Ensure venv is activated and run `pip install -r requirements.txt`

**Q: "Port 8000 already in use"**
- A: Run on different port: `uvicorn main:app --reload --port 8001`

---

For detailed information, see README.md
