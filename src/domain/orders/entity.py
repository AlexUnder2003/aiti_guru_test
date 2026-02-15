from datetime import datetime
from enum import Enum
from typing import Annotated

from pydantic import BaseModel, BeforeValidator

from domain.orders.exceptions import PaymentAmountExceedsTotalPriceException

# Из БД может прийти Decimal — приводим к float для использования entity как DTO
_float_from_db = BeforeValidator(lambda x: float(x) if hasattr(x, "__float__") else x)


class OrderPaymentStatus(Enum):
    UNPAID = "unpaid"
    PARTIALLY_PAID = "partially_paid"
    PAID = "paid"


class OrderItem(BaseModel):
    id: int
    quantity: int
    price: Annotated[float, _float_from_db]
    created_at: datetime
    updated_at: datetime


class Order(BaseModel):
    id: int
    total_amount: Annotated[float, _float_from_db]
    paid_amount: Annotated[float, _float_from_db] = 0.0
    payment_status: OrderPaymentStatus = OrderPaymentStatus.UNPAID
    created_at: datetime
    updated_at: datetime
    items: list[OrderItem] = []

    def update_paid_amount(self, payment_amount: float) -> None:
        if payment_amount < 0 or payment_amount > self.total_amount:
            raise PaymentAmountExceedsTotalPriceException(
                "payment_amount must be between 0 and total_amount"
            )
        self.paid_amount = payment_amount
        self.updated_at = datetime.now()
        if payment_amount <= 0:
            self.payment_status = OrderPaymentStatus.UNPAID
        elif payment_amount >= self.total_amount:
            self.payment_status = OrderPaymentStatus.PAID
        else:
            self.payment_status = OrderPaymentStatus.PARTIALLY_PAID
