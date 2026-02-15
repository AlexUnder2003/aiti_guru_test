from domain.orders.entity import Order
from domain.orders.repository import OrderRepository


class OrderUseCases:
    def __init__(self, order_repository: OrderRepository):
        self.order_repository = order_repository

    async def create_order(self, order: Order) -> None:
        await self.order_repository.save(order)

    async def get_order(self, order_id: int) -> Order | None:
        return await self.order_repository.get_by_id(order_id)
