from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class CreatePaymentRequest(BaseModel):
    amount: float = Field(..., gt=0, description="Сумма платежа")
    payment_type: Literal["cash", "acquiring"] = Field(
        ..., description="Тип платежа: cash или acquiring"
    )


class PaymentResponse(BaseModel):
    id: int | None
    order_id: int
    amount: float
    payment_type: str
    status: str
    bank_payment_id: int | None = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = False
