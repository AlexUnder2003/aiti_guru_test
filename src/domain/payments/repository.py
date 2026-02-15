from typing import Protocol

from domain.payments.entity import Payment
from domain.shared.repository import Repository


class PaymentRepository(Repository[Payment], Protocol):
    async def get_by_id(self, payment_id: int) -> Payment | None: ...

    async def get_by_order_id(self, order_id: int) -> list[Payment]: ...

    async def save(self, payment: Payment) -> None: ...
