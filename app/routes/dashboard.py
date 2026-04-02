from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app import models

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


# Dashboard Summary
@router.get("/summary")
def get_summary(db: Session = Depends(get_db)):

    total_income = db.query(func.sum(models.FinancialRecord.amount))\
        .filter(models.FinancialRecord.type == "income").scalar() or 0

    total_expense = db.query(func.sum(models.FinancialRecord.amount))\
        .filter(models.FinancialRecord.type == "expense").scalar() or 0

    net_balance = total_income - total_expense

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "net_balance": net_balance
    }


# Category-wise Expense Summary
@router.get("/category-summary")
def category_summary(db: Session = Depends(get_db)):

    results = db.query(
        models.FinancialRecord.category,
        func.sum(models.FinancialRecord.amount)
    ).filter(
        models.FinancialRecord.type == "expense"
    ).group_by(
        models.FinancialRecord.category
    ).all()

    return {category: total for category, total in results}


# Monthly Expense Trends
@router.get("/monthly-trends")
def monthly_trends(db: Session = Depends(get_db)):

    results = db.query(
        func.strftime("%Y-%m", models.FinancialRecord.date),
        func.sum(models.FinancialRecord.amount)
    ).filter(
        models.FinancialRecord.type == "expense"
    ).group_by(
        func.strftime("%Y-%m", models.FinancialRecord.date)
    ).all()

    return {month: total for month, total in results}

@router.get("/recent-records")
def recent_records(db: Session = Depends(get_db)):

    records = db.query(models.FinancialRecord)\
        .order_by(models.FinancialRecord.date.desc())\
        .limit(5)\
        .all()

    return records