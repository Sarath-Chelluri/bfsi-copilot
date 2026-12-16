from pydantic import BaseModel, Field
from typing import Literal

class CaseCreate(BaseModel):
    company_name : str = Field(min_length=1)
    fiscal_year : int = Field(ge=2000)
    description : str = Field(min_length=10)

class CaseResponse(BaseModel):
    id: int
    company_name : str
    fiscal_year : int
    description : str
    status : Literal["Pending", "Reviewing", "Completed"]
    risk_score : int

class CaseStatusUpdate(BaseModel):
    status : Literal["Pending", "Reviewing", "Completed"]