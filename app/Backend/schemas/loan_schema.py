from datetime import datetime
from pydantic import BaseModel, Field

class LoanSchemaRequest(BaseModel):
    loan_amount: int = Field(ge=10_000, le=1_000_000, description="Сумма займа")
    income: int = Field(gt=0, description="Заработная плата")
    term_months: int = Field(ge=1, le=36, description="Срок займа в месяцах")
    employment: str = Field(min_length=3, max_length=50, description="Тип занятости")
    full_name: str = Field(min_length=2, max_length=50, description="ФИО")
    IIN: str = Field(min_length=12, max_length=12, pattern=r"^\d{12}$", description="ИИН (12 цифр)")

class LoanSchemaResponse(BaseModel):
    status: str
    amount: float
    interest_rate: float
    total_repayment: float
    payment_date: datetime
    loan_expiration: datetime
    reason: str | None = None