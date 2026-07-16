from fastapi import Depends, FastAPI
from sqlalchemy import extract, func
from database import Base, engine, get_db
from models import Expense
from schemas import ExpenseCreate, ExpenseResponse
from sqlalchemy.orm import Session

app=FastAPI()

Base.metadata.create_all(bind=engine)

Total_SALARY=50000

@app.post("/expense/")
def create_expense(expense: ExpenseCreate, db: Session = Depends(get_db)):
    new_expense=Expense(**expense.model_dump())
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    return {"expense_id": new_expense.id, "name": new_expense.name, "amount": new_expense.amount, "Category": new_expense.Category}
    
@app.get("/expense/")
def get_expenses(db: Session = Depends(get_db)):
    return db.query(Expense).all()
    


@app.get("/expense/month/{year}/{month}")
def get_expenses_by_month(year: int, month: int, db: Session = Depends(get_db)):
    return  db.query(Expense).filter(
        extract('year', Expense.created_at) == year,
        extract('month', Expense.created_at) == month
    ).all()
    
@app.get("/total")
def totals(db: Session=Depends(get_db)):
    total_expenses = db.query(func.sum(Expense.amount)).scalar() or 0
    return {"total_expenses": total_expenses, "remaining_salary": Total_SALARY - total_expenses}