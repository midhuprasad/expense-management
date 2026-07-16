from pydantic import BaseModel



class ExpenseCreate(BaseModel):
    name: str
    amount: float
    Category: str

class ExpenseResponse(ExpenseCreate):
    expense_id: int
    
    class Config:
        from_attributes = True