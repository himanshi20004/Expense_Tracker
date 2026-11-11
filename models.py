from datetime import date
from typing import Optional
from sqlmodel import SQLModel, Field

class ExpenseBase(SQLModel):
    title: str = Field(min_length=1, max_length=100)
    amount: float = Field(gt=0, description="Amount must be greater than 0")
    category: str = Field(index=True)  # e.g., "food", "transport", "bills"
    expense_date: date = Field(default_factory=date.today)
    notes: Optional[str] = None

# Database Table Model
class Expense(ExpenseBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

# Request Schema for POST
class ExpenseCreate(ExpenseBase):
    pass

# Request Schema for PATCH (all fields optional)
class ExpenseUpdate(SQLModel):
    title: Optional[str] = None
    amount: Optional[float] = Field(default=None, gt=0)
    category: Optional[str] = None
    expense_date: Optional[date] = None
    notes: Optional[str] = None