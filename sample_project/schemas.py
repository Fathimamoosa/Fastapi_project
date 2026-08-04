from pydantic import BaseModel

class ExpenseCreate(BaseModel):
    name: str
    amount: float
    category: str


class ExpenseResponse(ExpenseCreate):
    expense_id: int
    class config:
        from_attributes = True


class TotalResponse(BaseModel):
    total_salary: float
    total_expense: float
    remining_amount: float

