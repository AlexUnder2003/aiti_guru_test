from datetime import datetime, timezone

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from domain.orders.entity import Order, OrderItem
from domain.orders.repository import OrderRepository

from . import queries


class SqlOrderRepository(OrderRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, order_id: int) -> Order | None:
        result = await self._session.execute(
            text(queries.GET_BY_ID), {"order_id": order_id}
        )
        row = result.mappings().first()
        if row is None:
            return None
        order_data = dict(row)
        items_result = await self._session.execute(
            text(queries.GET_ITEMS_BY_ORDER_ID), {"order_id": order_id}
        )
        order_data["items"] = [
            OrderItem.model_validate(dict(r)) for r in items_result.mappings()
        ]
        return Order.model_validate(order_data)

    async def save(self, order: Order) -> None:
        now = datetime.now(timezone.utc)
        if order.id == 0 or await self.get_by_id(order.id) is None:
            result = await self._session.execute(
                text(queries.INSERT),
                {
                    "total_amount": order.total_amount,
                    "paid_amount": order.paid_amount,
                    "payment_status": order.payment_status.value,
                    "created_at": order.created_at if order.created_at else now,
                    "updated_at": order.updated_at if order.updated_at else now,
                },
            )
            row = result.mappings().first()
            if row:
                order.id = row["id"]
            for item in order.items:
                item_result = await self._session.execute(
                    text(queries.INSERT_ITEM),
                    {
                        "order_id": order.id,
                        "quantity": item.quantity,
                        "price": item.price,
                        "created_at": item.created_at or now,
                        "updated_at": item.updated_at or now,
                    },
                )
                item_row = item_result.mappings().first()
                if item_row:
                    item.id = item_row["id"]
        else:
            await self._session.execute(
                text(queries.UPDATE),
                {
                    "id": order.id,
                    "total_amount": order.total_amount,
                    "paid_amount": order.paid_amount,
                    "payment_status": order.payment_status.value,
                    "updated_at": now,
                },
            )
