
from datetime import date
from pydantic import BaseModel, Field, ConfigDict


class ExpenseCreate(BaseModel):
    """Új kiadás adatainak ellenőrzése."""
    title: str = Field(min_length=2, max_length=100)
    amount: float = Field(gt=0)
    category: str = Field(min_length=2, max_length=50)
    date: date


class ExpenseResponse(BaseModel):
    """Kiadás API-válasza."""
    id: int
    title: str
    amount: float
    category: str
    date: date

    model_config = ConfigDict(from_attributes=True)
