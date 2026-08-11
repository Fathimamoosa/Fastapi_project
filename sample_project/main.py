from datetime import date
from fastapi import FastAPI,Depends, HTTPException, Request
from sqlalchemy import extract, func
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi.response import JSONResponse

from database import Base, engine, SessionLocal
import models as models
import schemas as schemas

Base.metadata.create_all(bind=engine)
app=FastAPI(title="expense listing")

@app.expection_handler(Exception)
async def global_exception_handler(
    request: Request,
    exc:   Exception
):
    return JSONResponse(
        status_code=500,
        content={
            "detail" : "internal server error"
        }
    )

def get_db():
    db= SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return{
        "message": "Im ready to display"
    }

@app.post("/expense/", status_code=201)
def create_expense(
    expense:schemas.ExpenseCreate,
    db: Session=Depends(get_db)
):
    try:
        db_expense= models.Expense(
            name=expense.name,
            amount=expense.amount,
            category=expense.category
        )
        db.add(db_expense)
        db.commit()
        db.refresh(db_expense)
        return db_expense

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code =500,
            detail="details error"
        )
        

@app.get("/expenses", response_model=list[schemas.ExpenseResponse])
def get_expenses(db: Session= Depends(get_db)):
    try:
        expenses = db.query(models.Expense).all()
        return expenses
    except Exception:
        raise HTTPException(
            status_code = 500,
            detail="Failed to retreive the expenses"
        )


@app.get("/expenses/category/{category}")
def category_filter(category: str, db: Session= Depends(get_db)):
    expenses = db.query(models.Expense).filter(
        models.Expense.category == category
    ).all()

@app.get("/expenses/month/{year}/{month}")
def month_filter(
    year:int,
    month: int,
    db: Session= Depends(get_db)
): 
    if month < 1 or month > 12:
        raise HTTPException(
            status_code = 400,
            detail="Month must be between 1 to 12"
        )
    try:
        expenses = (db.query(models.Expense).filter(
            extract("year", models.Expense.expense_date) == year,
            extract("month", models.Expense.expense_date) == month
        ).all()
        )
        return expenses
    except Exception:
        raise HTTPException(
            status_code= 500,
            detail="failed to receive expense"
        )

@app.get("/totals")
def totals(db: Session= Depends(get_db)):
    total_expense = db.query(
        func.sum(models.Expense.amount)
    ).scalar()
    if total_expense is None:
        total_expense = 0

    salary = db.query(
        models.Salary
    ).first()

    if salary:
        total_salary = salary.salary_amount

    else:
        total_salary = 0

    remining = total_salary - total_expense
    return {
        "total_salary": total_salary,
        "total_expense": total_expense,
        "remining_amount": remining

    }
    




