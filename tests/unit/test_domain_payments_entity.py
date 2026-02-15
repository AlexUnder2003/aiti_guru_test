from datetime import datetime
from unittest.mock import AsyncMock

import pytest

from domain.payments.entity import AcquiringPayment, CashPayment
from domain.payments.exceptions import PaymentAlreadyRefundedException
from domain.payments.value_objects import PaymentStatus, PaymentType


def _cash_payment(order_id: int = 1, amount: float = 50.0, status: PaymentStatus = PaymentStatus.COMPLETED):
    now = datetime.now()
    return CashPayment(
        order_id=order_id,
        amount=amount,
        created_at=now,
        updated_at=now,
        status=status,
    )


def _acquiring_payment(order_id: int = 1, amount: float = 50.0, status: PaymentStatus = PaymentStatus.COMPLETED):
    now = datetime.now()
    return AcquiringPayment(
        order_id=order_id,
        amount=amount,
        created_at=now,
        updated_at=now,
        status=status,
    )


@pytest.mark.asyncio
async def test_cash_payment_add_payment_sets_completed():
    payment = _cash_payment()
    await payment.add_payment(None)
    assert payment.status == PaymentStatus.COMPLETED


@pytest.mark.asyncio
async def test_cash_payment_refund_sets_refunded():
    payment = _cash_payment()
    await payment.refund()
    assert payment.status == PaymentStatus.REFUNDED


@pytest.mark.asyncio
async def test_cash_payment_refund_twice_raises():
    payment = _cash_payment()
    await payment.refund()
    with pytest.raises(PaymentAlreadyRefundedException):
        await payment.refund()


@pytest.mark.asyncio
async def test_acquiring_payment_add_payment_sets_bank_id_and_completed():
    payment = _acquiring_payment()
    bank = AsyncMock()
    bank.add_payment = AsyncMock(return_value={"bank_payment_id": 999})
    await payment.add_payment(bank)
    assert payment.bank_payment_id == 999
    assert payment.status == PaymentStatus.COMPLETED


@pytest.mark.asyncio
async def test_acquiring_payment_refund_sets_refunded():
    payment = _acquiring_payment()
    await payment.refund()
    assert payment.status == PaymentStatus.REFUNDED


@pytest.mark.asyncio
async def test_acquiring_payment_refund_twice_raises():
    payment = _acquiring_payment()
    await payment.refund()
    with pytest.raises(PaymentAlreadyRefundedException):
        await payment.refund()
