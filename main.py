from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Employee Management API")

# Employee data model
class Employee(BaseModel):
    id: int
    name: str
    role: str
    salary: float


# Temporary employee storage
employees = [
    Employee(id=1, name="Rahul", role="Developer", salary=50000),
    Employee(id=2, name="Priya", role="Tester", salary=45000)
]


@app.get("/")
def home():
    return {"message": "Welcome to Employee Management API"}


@app.get("/employees")
def get_employees():
    return employees


@app.post("/employees")
def add_employee(employee: Employee):
    employees.append(employee)
    return {"message": "Employee added successfully", "employee": employee}


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    for employee in employees:
        if employee.id == employee_id:
            return employee

    raise HTTPException(status_code=404, detail="Employee not found")
