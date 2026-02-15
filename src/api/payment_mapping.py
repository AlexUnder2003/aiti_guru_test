"""Маппинг типа платежа из API (path/body) в доменный класс платежа."""

from domain.payments.entity import AcquiringPayment, CashPayment
from domain.payments.value_objects import PaymentType

PAYMENT_TYPE_TO_CLASS: dict[PaymentType, type[AcquiringPayment] | type[CashPayment]] = {
    PaymentType.CASH: CashPayment,
    PaymentType.ACQUIRING: AcquiringPayment,
}


def get_payment_class(
    payment_type: PaymentType,
) -> type[AcquiringPayment] | type[CashPayment]:
    """Возвращает класс платежа по типу из API."""
    if payment_type not in PAYMENT_TYPE_TO_CLASS:
        raise ValueError(f"Unknown payment_type: {payment_type!r}")
    return PAYMENT_TYPE_TO_CLASS[payment_type]
