from fastapi import APIRouter, HTTPException, status
from schemas import DepartmentCreate, DepartmentUpdate, DepartmentResponse
from database import execute_query, execute_update, execute_update_return_id

router = APIRouter(prefix="/api/departments", tags=["Departments"])

# CREATE - Add a new department
@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_department(department: DepartmentCreate):
    """Create a new department"""
    try:
        query = """
        INSERT INTO departments (name, description, phone)
        VALUES (%s, %s, %s)
        RETURNING id
        """
        department_id = execute_update_return_id(query, (
            department.name,
            department.description,
            department.phone
        ))
        return {"id": department_id, "message": "Department created successfully"}
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))

# READ - Get all departments
@router.get("/", response_model=list)
async def get_all_departments():
    """Get all departments"""
    try:
        query = "SELECT * FROM departments ORDER BY id DESC"
        departments = execute_query(query, fetch_all=True)
        return departments if departments else []
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# READ - Get department by ID
@router.get("/{department_id}", response_model=dict)
async def get_department(department_id: int):
    """Get a specific department by ID"""
    try:
        query = "SELECT * FROM departments WHERE id = %s"
        department = execute_query(query, (department_id,), fetch_one=True, fetch_all=False)
        if not department:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Department with ID {department_id} not found")
        return department
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(error))

# UPDATE - Update department
@router.put("/{department_id}", response_model=dict)
async def update_department(department_id: int, department: DepartmentUpdate):
    """Update a department"""
    try:
        # Check if department exists
        check_query = "SELECT * FROM departments WHERE id = %s"
        existing_department = execute_query(check_query, (department_id,), fetch_one=True, fetch_all=False)
        if not existing_department:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Department with ID {department_id} not found")
        
        # Build update query dynamically
        update_fields = []
        params = []
        department_dict = department.model_dump(exclude_unset=True)
        
        for field, value in department_dict.items():
            update_fields.append(f"{field} = %s")
            params.append(value)
        
        if not update_fields:
            return {"message": "No fields to update"}
        
        params.append(department_id)
        query = f"UPDATE departments SET {', '.join(update_fields)}, updated_at = CURRENT_TIMESTAMP WHERE id = %s"
        
        execute_update(query, params)
        return {"message": "Department updated successfully"}
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))

# DELETE - Delete department
@router.delete("/{department_id}", response_model=dict)
async def delete_department(department_id: int):
    """Delete a department"""
    try:
        # Check if department exists
        check_query = "SELECT * FROM departments WHERE id = %s"
        existing_department = execute_query(check_query, (department_id,), fetch_one=True, fetch_all=False)
        if not existing_department:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Department with ID {department_id} not found")
        
        query = "DELETE FROM departments WHERE id = %s"
        execute_update(query, (department_id,))
        return {"message": "Department deleted successfully"}
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))
