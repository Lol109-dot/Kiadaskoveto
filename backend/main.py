from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from backend.database import Base, engine, get_db
from backend.models import Expense
from backend.schemas import ExpenseCreate, ExpenseResponse

app = FastAPI(title="Kiadáskövető API")

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "A Kiadáskövető API működik!"}


@app.post("/expenses", response_model=ExpenseResponse)
def create_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db)
):
    new_expense = Expense(**expense.model_dump())

    try:
        db.add(new_expense)
        db.commit()
        db.refresh(new_expense)
        return new_expense
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Nem sikerült menteni a kiadást."
        )


@app.get("/expenses", response_model=list[ExpenseResponse])
def get_expenses(db: Session = Depends(get_db)):
    return db.query(Expense).order_by(Expense.date.desc()).all()


@app.get("/statistics")
def get_statistics(db: Session = Depends(get_db)):
    total = db.query(func.sum(Expense.amount)).scalar() or 0
    count = db.query(Expense).count()

    return {
        "total_expenses": round(total, 2),
        "expense_count": count
    }
