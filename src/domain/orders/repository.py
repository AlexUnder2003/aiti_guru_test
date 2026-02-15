from typing import Protocol

from domain.orders.entity import Order
from domain.shared.repository import Repository


class OrderRepository(Repository[Order], Protocol):
    async def get_by_id(self, order_id: int) -> Order | None:
        # GET ORDER AND RAISE ORDERNOTFOUNDEXCEPTION IF NOT FOUND
        pass

    async def save(self, order: Order) -> None:
        # SAVE ORDER
        pass
