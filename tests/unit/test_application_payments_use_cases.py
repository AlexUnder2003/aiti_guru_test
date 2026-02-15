from datetime import datetime
from unittest.mock import AsyncMock

import pytest

from application.payments.use_cases import PaymentUseCases
from domain.orders.entity import Order, OrderPaymentStatus
from domain.orders.exceptions import OrderNotFoundException
from domain.payments.entity import CashPayment
from domain.payments.exceptions import PaymentAlreadyRefundedException, PaymentNotFoundException
from domain.payments.value_objects import PaymentStatus


def _order(order_id: int = 1, total: float = 100.0, paid: float = 0.0) -> Order:
    now = datetime.now()
    return Order(
        id=order_id,
        total_amount=total,
        paid_amount=paid,
        payment_status=OrderPaymentStatus.UNPAID if paid <= 0 else OrderPaymentStatus.PAID,
        created_at=now,
        updated_at=now,
    )


def _cash_payment(payment_id: int = 1, order_id: int = 1, amount: float = 50.0):
    now = datetime.now()
    p = CashPayment(order_id=order_id, amount=amount, created_at=now, updated_at=now)
    p.id = payment_id
    return p


@pytest.fixture
def order_repo():
    return AsyncMock()


@pytest.fixture
def payment_repo():
    return AsyncMock()


@pytest.fixture
def use_cases(order_repo, payment_repo):
    return PaymentUseCases(
        payment_repository=payment_repo,
        order_repository=order_repo,
    )


@pytest.mark.asyncio
async def test_deposit_order_not_found_raises(use_cases, order_repo, payment_repo):
    order_repo.get_by_id.return_value = None
    with pytest.raises(OrderNotFoundException):
        await use_cases.deposit(
            order_id=999,
            amount=50.0,
            payment_type=CashPayment,
            bank_api_service=None,
        )
    order_repo.get_by_id.assert_awaited_once_with(999)
    payment_repo.save.assert_not_awaited()


@pytest.mark.asyncio
async def test_deposit_success_saves_order_and_payment(use_cases, order_repo, payment_repo):
    order = _order(order_id=1, total=100.0, paid=0.0)
    order_repo.get_by_id.return_value = order
    payment_repo.save.return_value = None
    order_repo.save.return_value = None

    payment = await use_cases.deposit(
        order_id=1,
        amount=50.0,
        payment_type=CashPayment,
        bank_api_service=None,
    )

    assert payment.amount == 50.0
    assert payment.order_id == 1
    assert order.paid_amount == 50.0
    assert order.payment_status == OrderPaymentStatus.PARTIALLY_PAID
    payment_repo.save.assert_awaited_once()
    order_repo.save.assert_awaited_once_with(order)


@pytest.mark.asyncio
async def test_refund_payment_not_found_raises(use_cases, payment_repo):
    payment_repo.get_by_id.return_value = None
    with pytest.raises(PaymentNotFoundException):
        await use_cases.refund(payment_id=999)
    payment_repo.get_by_id.assert_awaited_once_with(999)
    payment_repo.save.assert_not_awaited()


@pytest.mark.asyncio
async def test_refund_order_not_found_raises(use_cases, order_repo, payment_repo):
    payment = _cash_payment(payment_id=1, order_id=1)
    payment_repo.get_by_id.return_value = payment
    order_repo.get_by_id.return_value = None
    with pytest.raises(OrderNotFoundException):
        await use_cases.refund(payment_id=1)
    order_repo.get_by_id.assert_awaited_with(1)
    payment_repo.save.assert_not_awaited()


@pytest.mark.asyncio
async def test_refund_success_updates_order_and_payment(use_cases, order_repo, payment_repo):
    order = _order(order_id=1, total=100.0, paid=50.0)
    payment = _cash_payment(payment_id=1, order_id=1, amount=50.0)
    payment.status = PaymentStatus.COMPLETED
    payment_repo.get_by_id.return_value = payment
    order_repo.get_by_id.return_value = order

    result = await use_cases.refund(payment_id=1)

    assert result.status == PaymentStatus.REFUNDED
    assert order.paid_amount == 0.0
    assert order.payment_status == OrderPaymentStatus.UNPAID
    payment_repo.save.assert_awaited_once()
    order_repo.save.assert_awaited_once_with(order)


@pytest.mark.asyncio
async def test_refund_already_refunded_raises(use_cases, order_repo, payment_repo):
    order = _order(order_id=1, total=100.0, paid=50.0)
    payment = _cash_payment(payment_id=1, order_id=1, amount=50.0)
    payment.status = PaymentStatus.REFUNDED
    payment_repo.get_by_id.return_value = payment
    order_repo.get_by_id.return_value = order

    with pytest.raises(PaymentAlreadyRefundedException):
        await use_cases.refund(payment_id=1)
