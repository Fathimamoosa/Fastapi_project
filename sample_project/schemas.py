from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class ExpenseCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    amount: float = Field(..., gt=0)
    category: str = Field(..., min_length=2, max_length=50)
    expense_date : datetime | None = None


class ExpenseResponse(ExpenseCreate):
    expense_id: int
    name:str
    amount:float
    category:str
    expense_date:datetime
    model_config = ConfigDict(from_attributes=True)


class TotalResponse(BaseModel):
    total_salary: float 
    total_expense: float 
    remining_amount: float 

