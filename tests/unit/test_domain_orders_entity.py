from datetime import datetime

import pytest

from domain.orders.entity import Order, OrderPaymentStatus
from domain.orders.exceptions import PaymentAmountExceedsTotalPriceException


def _order(total: float, paid: float = 0.0) -> Order:
    now = datetime.now()
    return Order(
        id=1,
        total_amount=total,
        paid_amount=paid,
        payment_status=OrderPaymentStatus.UNPAID if paid <= 0 else OrderPaymentStatus.PAID,
        created_at=now,
        updated_at=now,
    )


def test_update_paid_amount_to_zero_stays_unpaid():
    order = _order(100.0, 50.0)
    order.update_paid_amount(0)
    assert order.paid_amount == 0
    assert order.payment_status == OrderPaymentStatus.UNPAID


def test_update_paid_amount_partial():
    order = _order(100.0)
    order.update_paid_amount(30.0)
    assert order.paid_amount == 30.0
    assert order.payment_status == OrderPaymentStatus.PARTIALLY_PAID


def test_update_paid_amount_full():
    order = _order(100.0)
    order.update_paid_amount(100.0)
    assert order.paid_amount == 100.0
    assert order.payment_status == OrderPaymentStatus.PAID


def test_update_paid_amount_negative_raises():
    order = _order(100.0)
    with pytest.raises(PaymentAmountExceedsTotalPriceException):
        order.update_paid_amount(-10.0)


def test_update_paid_amount_exceeds_total_raises():
    order = _order(100.0)
    with pytest.raises(PaymentAmountExceedsTotalPriceException):
        order.update_paid_amount(150.0)
