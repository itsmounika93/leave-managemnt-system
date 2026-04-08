from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import get_db
import crud
from datetime import date
from fastapi import HTTPException

app = FastAPI()

# ---------------- EMPLOYEE ----------------

@app.post("/employees/")
def create_employee(name: str, email: str, db: Session = Depends(get_db)):
    return crud.create_employee(db, name, email)


@app.get("/employees/")
def get_all_employees(db: Session = Depends(get_db)):
    return crud.get_employees(db)


# ---------------- LEAVE ----------------

@app.post("/leave/")
def apply_leave(
    employee_id: int,
    leave_type: str,
    start_date: date,
    end_date: date,
    reason: str,
    db: Session = Depends(get_db)
):
    try:
        return crud.apply_leave(db, employee_id, leave_type, start_date, end_date, reason)
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/leave/{leave_id}")
def update_leave(leave_id: int, leave_type: str, reason: str, db: Session = Depends(get_db)):
    return crud.update_leave(db, leave_id, leave_type, reason)


@app.delete("/leave/{leave_id}")
def delete_leave(leave_id: int, db: Session = Depends(get_db)):
    return crud.delete_leave(db, leave_id)


@app.put("/leave/{leave_id}/approve")
def approve_leave(leave_id: int, db: Session = Depends(get_db)):
    return crud.approve_leave(db, leave_id)


@app.put("/leave/{leave_id}/reject")
def reject_leave(leave_id: int, db: Session = Depends(get_db)):
    return crud.reject_leave(db, leave_id)


# ---------------- VIEW ----------------

@app.get("/leaves/")
def get_all_leaves(db: Session = Depends(get_db)):
    return crud.get_leaves(db)


@app.get("/employees/{employee_id}/leaves")
def get_employee_leaves(employee_id: int, db: Session = Depends(get_db)):
    return crud.get_employee_leaves(db, employee_id)