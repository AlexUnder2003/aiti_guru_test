from datetime import datetime

from domain.orders.exceptions import OrderNotFoundException
from domain.orders.repository import OrderRepository
from domain.payments.entity import AcquiringPayment, CashPayment, Payment
from domain.payments.exceptions import PaymentNotFoundException
from domain.payments.repository import PaymentRepository
from domain.payments.services import BankApiService


class PaymentUseCases:
    def __init__(
        self,
        payment_repository: PaymentRepository,
        order_repository: OrderRepository,
    ):
        self._payments = payment_repository
        self._orders = order_repository

    async def deposit(
        self,
        order_id: int,
        amount: float,
        payment_type: AcquiringPayment | CashPayment,
        bank_api_service: BankApiService | None = None,
    ) -> Payment:
        order = await self._orders.get_by_id(order_id)
        if order is None:
            raise OrderNotFoundException(f"Order {order_id} not found")

        order.update_paid_amount(order.paid_amount + amount)

        now = datetime.now()
        payment = payment_type(
            order_id=order_id,
            amount=amount,
            created_at=now,
            updated_at=now,
        )
        await payment.add_payment(bank_api_service)

        await self._payments.save(payment)
        await self._orders.save(order)

        return payment

    async def refund(
        self,
        payment_id: int,
    ) -> Payment:
        payment = await self._payments.get_by_id(payment_id)
        if payment is None:
            raise PaymentNotFoundException(f"Payment {payment_id} not found")

        order = await self._orders.get_by_id(payment.order_id)
        if order is None:
            raise OrderNotFoundException(f"Order {payment.order_id} not found")

        order.update_paid_amount(order.paid_amount - payment.amount)

        await payment.refund()
        await self._payments.save(payment)

        await self._orders.save(order)

        return payment
