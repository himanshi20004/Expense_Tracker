from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select, func
from database import get_session
from models import Expense, ExpenseCreate, ExpenseUpdate

router = APIRouter(prefix="/expenses", tags=["Expenses"])

# 1. CREATE an expense
@router.post("/", response_model=Expense, status_code=201)
def create_expense(expense: ExpenseCreate, session: Session = Depends(get_session)):
    db_expense = Expense.model_validate(expense)
    session.add(db_expense)
    session.commit()
    session.refresh(db_expense)
    return db_expense

# 2. READ all expenses (with optional filtering)
@router.get("/", response_model=List[Expense])
def read_expenses(
    category: Optional[str] = None,
    min_amount: Optional[float] = Query(default=None, gt=0),
    session: Session = Depends(get_session)
):
    query = select(Expense)
    if category:
        query = query.where(Expense.category == category.lower())
    if min_amount:
        query = query.where(Expense.amount >= min_amount)
    return session.exec(query).all()

# 3. ANALYTICS: Total spending grouped by category
@router.get("/summary")
def get_spending_summary(session: Session = Depends(get_session)):
    statement = select(Expense.category, func.sum(Expense.amount)).group_by(Expense.category)
    results = session.exec(statement).all()
    return {
        "breakdown": [{"category": cat, "total": round(total, 2)} for cat, total in results],
        "grand_total": round(sum(total for _, total in results), 2)
    }

# 4. UPDATE an expense partially
@router.patch("/{expense_id}", response_model=Expense)
def update_expense(
    expense_id: int, 
    expense_update: ExpenseUpdate, 
    session: Session = Depends(get_session)
):
    db_expense = session.get(Expense, expense_id)
    if not db_expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    
    update_data = expense_update.model_dump(exclude_unset=True)
    db_expense.sqlmodel_update(update_data)
    session.add(db_expense)
    session.commit()
    session.refresh(db_expense)
    return db_expense

# 5. DELETE an expense
@router.delete("/{expense_id}")
def delete_expense(expense_id: int, session: Session = Depends(get_session)):
    db_expense = session.get(Expense, expense_id)
    if not db_expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    
    session.delete(db_expense)
    session.commit()
    return {"message": f"Expense {expense_id} deleted successfully"}