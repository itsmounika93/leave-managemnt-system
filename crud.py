from sqlalchemy.orm import Session
from models import Employee, LeaveRequest
from datetime import date

# create employee
def create_employee(db: Session, name: str, email: str):
    existing = db.query(Employee).filter(Employee.email == email).first()

    if existing:
        print("Employee already exists")
        return existing

    new_employee = Employee(name=name, email=email)
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee

#get employee by id
def get_employee(db: Session, employee_id: int):
    return db.query(Employee).filter(Employee.id == employee_id).first()

# get all employees
def get_all_employees(db: Session):
    return db.query(Employee).all()


# apply for leave
def apply_leave(db: Session, employee_id: int, leave_type: str, start_date: date, end_date: date, reason: str):
    existing= db.query(LeaveRequest).filter(
        LeaveRequest.employee_id == employee_id,
        LeaveRequest.start_date == start_date,
        LeaveRequest.end_date == end_date
    ).first()

    if existing:
        raise ValueError("Duplicate leave request")

    
def apply_leave(db: Session, employee_id: int, leave_type: str, start_date: date, end_date: date, reason: str):

    # check overlapping leave
    existing = db.query(LeaveRequest).filter(
        LeaveRequest.employee_id == employee_id,
        LeaveRequest.start_date <= end_date,
        LeaveRequest.end_date >= start_date
    ).first()

    if existing:
        raise ValueError("Overlapping leave request exists")

    new_leave = LeaveRequest(
        employee_id=employee_id,
        leave_type=leave_type,
        start_date=start_date,
        end_date=end_date,
        reason=reason
    )

    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)

    return new_leave
    
    

# get leave requests for an employee
def get_leaves_by_employee(db: Session, employee_id: int):
    return db.query(LeaveRequest).filter(LeaveRequest.employee_id == employee_id).all()

#update leave request
def update_leave(db: Session, leave_id: int, leave_type: str, reason: str):
    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()

    if not leave:
        raise ValueError("Leave not found")

    if leave.status != "Pending":
        raise ValueError("Only pending leaves can be updated")

    leave.leave_type = leave_type
    leave.reason = reason

    db.commit()
    db.refresh(leave)

    return leave

# delete leave request
def delete_leave(db: Session, leave_id: int):
    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()

    if not leave:
        raise ValueError("Leave not found")

    if leave.status != "Pending":
        raise ValueError("Only pending leaves can be deleted")

    db.delete(leave)
    db.commit()

    return {"message": "Leave deleted successfully"}

#approve leave request
def approve_leave(db: Session, leave_id: int):
    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()

    if not leave:
        raise ValueError("Leave not found")

    if leave.status != "Pending":
        raise ValueError("Only pending leave can be approved")

    leave.status = "Approved"

    db.commit()
    db.refresh(leave)

    return leave

# reject leave request
def reject_leave(db: Session, leave_id: int):
    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()

    if not leave:
        raise ValueError("Leave not found")

    if leave.status != "Pending":
        raise ValueError("Only pending leave can be rejected")

    leave.status = "Rejected"

    db.commit()
    db.refresh(leave)

    return leave


def update_leave_status(db, leave_id: int, status: str):
    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()

    if not leave:
        raise ValueError("Leave not found")

    if leave.status != "Pending":
        raise ValueError("Only pending leaves can be updated")

    if status not in ["Approved", "Rejected"]:
        raise ValueError("Invalid status")

    leave.status = status
    db.commit()
    db.refresh(leave)

    return leave

# get all leaves (Admin)
def get_all_leaves(db):
    return db.query(LeaveRequest).all()


# get leaves by employee
def get_employee_leaves(db, employee_id: int):
    return db.query(LeaveRequest).filter(
        LeaveRequest.employee_id == employee_id
    ).all()

# get all employees
def get_employees(db):
    return db.query(Employee).all()


# get all leaves
def get_leaves(db):
    return db.query(LeaveRequest).all()


# get leaves by employee
def get_employee_leaves(db, employee_id: int):
    return db.query(LeaveRequest).filter(
        LeaveRequest.employee_id == employee_id
    ).all()