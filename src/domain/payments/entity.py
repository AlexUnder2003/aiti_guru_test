from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from pydantic import BaseModel

from domain.payments.exceptions import PaymentAlreadyRefundedException
from domain.payments.value_objects import PaymentStatus, PaymentType

if TYPE_CHECKING:
    from domain.payments.services import BankApiService


class Payment(BaseModel):
    id: int | None = None
    order_id: int
    amount: float
    payment_type: PaymentType
    status: PaymentStatus = PaymentStatus.COMPLETED
    created_at: datetime
    updated_at: datetime


class AcquiringPayment(Payment):
    payment_type: PaymentType = PaymentType.ACQUIRING
    bank_payment_id: int | None = None

    async def add_payment(self, bank_api_service: BankApiService) -> "AcquiringPayment":
        try:
            response = await bank_api_service.add_payment(self)
            self.bank_payment_id = response["bank_payment_id"]
            self.status = PaymentStatus.COMPLETED
            self.updated_at = datetime.now()
            return self
        except Exception:
            raise

    async def refund(self) -> "AcquiringPayment":
        if self.status == PaymentStatus.REFUNDED:
            raise PaymentAlreadyRefundedException(
                f"Payment {self.id} is already refunded"
            )
        self.status = PaymentStatus.REFUNDED
        self.updated_at = datetime.now()
        return self


class CashPayment(Payment):
    payment_type: PaymentType = PaymentType.CASH

    async def add_payment(
        self,
        bank_api_service: BankApiService | None = None,
    ) -> "CashPayment":
        self.status = PaymentStatus.COMPLETED
        self.updated_at = datetime.now()
        return self

    async def refund(
        self,
    ) -> "CashPayment":
        if self.status == PaymentStatus.REFUNDED:
            raise PaymentAlreadyRefundedException(
                f"Payment {self.id} is already refunded"
            )
        self.status = PaymentStatus.REFUNDED
        self.updated_at = datetime.now()
        return self
