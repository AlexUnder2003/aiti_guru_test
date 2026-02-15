from typing import Annotated

from fastapi import APIRouter, Depends

from api.dependencies import Session, get_bank_api, get_payment_use_cases
from api.payment_mapping import get_payment_class
from api.schemas.payments import CreatePaymentRequest, PaymentResponse
from application.payments.use_cases import PaymentUseCases
from domain.payments.entity import Payment
from domain.payments.services import BankApiService
from domain.payments.value_objects import PaymentType

router = APIRouter(tags=["payments"])


@router.post(
    "/orders/{order_id}/payments",
    response_model=PaymentResponse,
    status_code=201,
    summary="Создать платёж по заказу",
)
async def create_payment(
    order_id: int,
    body: CreatePaymentRequest,
    session: Session,
    use_cases: Annotated[PaymentUseCases, Depends(get_payment_use_cases)],
    bank_api: Annotated[BankApiService, Depends(get_bank_api)],
) -> PaymentResponse:
    payment_class = get_payment_class(body.payment_type)
    bank = bank_api if body.payment_type == PaymentType.ACQUIRING else None
    payment = await use_cases.deposit(
        order_id=order_id,
        amount=body.amount,
        payment_type=payment_class,
        bank_api_service=bank,
    )
    await session.commit()
    return payment


@router.post(
    "/payments/{payment_id}/refund",
    response_model=Payment,
    summary="Вернуть платёж",
)
async def refund_payment(
    payment_id: int,
    session: Session,
    use_cases: Annotated[PaymentUseCases, Depends(get_payment_use_cases)],
) -> Payment:
    payment = await use_cases.refund(payment_id=payment_id)
    await session.commit()
    return payment
