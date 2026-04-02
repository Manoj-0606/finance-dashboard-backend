from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas
from app.utils.role_checker import check_role   # import role checker

router = APIRouter(prefix="/records", tags=["Records"])


@router.post("/")
def create_record(record: schemas.RecordCreate, db: Session = Depends(get_db)):

    user_role = "admin"   # simulated user role
    check_role(user_role, ["admin"])   # only admin can create records

    db_record = models.FinancialRecord(
        amount=record.amount,
        type=record.type,
        category=record.category,
        date=record.date,
        notes=record.notes
    )

    db.add(db_record)
    db.commit()
    db.refresh(db_record)

    return db_record


@router.get("/")
def get_records(
    type: str | None = None,
    category: str | None = None,
    date: str | None = None,
    db: Session = Depends(get_db)
):

    user_role = "analyst"   # viewer/analyst/admin allowed
    check_role(user_role, ["viewer", "analyst", "admin"])

    query = db.query(models.FinancialRecord)

    if type:
        query = query.filter(models.FinancialRecord.type == type)

    if category:
        query = query.filter(models.FinancialRecord.category == category)

    if date:
        query = query.filter(models.FinancialRecord.date == date)

    return query.all()


@router.put("/{record_id}")
def update_record(record_id: int, record: schemas.RecordCreate, db: Session = Depends(get_db)):

    user_role = "admin"
    check_role(user_role, ["admin"])   # only admin can update

    db_record = db.query(models.FinancialRecord).filter(
        models.FinancialRecord.id == record_id
    ).first()

    db_record.amount = record.amount
    db_record.type = record.type
    db_record.category = record.category
    db_record.date = record.date
    db_record.notes = record.notes

    db.commit()

    return db_record


@router.delete("/{record_id}")
def delete_record(record_id: int, db: Session = Depends(get_db)):

    user_role = "admin"
    check_role(user_role, ["admin"])   # only admin can delete

    db_record = db.query(models.FinancialRecord).filter(
        models.FinancialRecord.id == record_id
    ).first()

    db.delete(db_record)
    db.commit()

    return {"message": "Record deleted"}