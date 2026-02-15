from datetime import datetime, timezone

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from domain.payments.entity import AcquiringPayment, CashPayment, Payment
from domain.payments.repository import PaymentRepository
from domain.payments.value_objects import PaymentType

from . import queries


def _row_to_payment(row: dict) -> Payment:
    """Собираем доменную сущность из строки БД (нужный подкласс по payment_type)."""
    data = dict(row)
    if data.get("payment_type") == PaymentType.ACQUIRING.value:
        return AcquiringPayment.model_validate(data)
    return CashPayment.model_validate(data)


def _refresh_payment_from_row(payment: Payment, row: dict) -> None:
    """Обновляет сущность payment полями из строки БД (после INSERT/UPDATE RETURNING)."""
    refreshed = _row_to_payment(row)
    for name, value in refreshed.model_dump().items():
        if hasattr(payment, name):
            setattr(payment, name, value)


class SqlPaymentRepository(PaymentRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, payment_id: int) -> Payment | None:
        result = await self._session.execute(
            text(queries.GET_BY_ID), {"payment_id": payment_id}
        )
        row = result.mappings().first()
        if row is None:
            return None
        return _row_to_payment(dict(row))

    async def get_by_order_id(self, order_id: int) -> list[Payment]:
        result = await self._session.execute(
            text(queries.GET_BY_ORDER_ID), {"order_id": order_id}
        )
        return [_row_to_payment(dict(r)) for r in result.mappings()]

    async def save(self, payment: Payment) -> None:
        now = datetime.now(timezone.utc)
        bank_payment_id = getattr(payment, "bank_payment_id", None)
        result = await self._session.execute(
            text(queries.UPSERT),
            {
                "id": payment.id if payment.id else 0,
                "order_id": payment.order_id,
                "amount": payment.amount,
                "payment_type": payment.payment_type.value,
                "status": payment.status.value,
                "bank_payment_id": bank_payment_id,
                "created_at": payment.created_at if payment.created_at else now,
                "updated_at": payment.updated_at if payment.updated_at else now,
            },
        )
        row = result.mappings().first()
        if row:
            _refresh_payment_from_row(payment, dict(row))
