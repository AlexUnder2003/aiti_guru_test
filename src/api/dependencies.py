from typing import Annotated

from fastapi import Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from application.payments.use_cases import PaymentUseCases
from core.config import settings
from core.db import get_session
from domain.payments.services import BankApiService
from infrastructure.repositories import SqlOrderRepository, SqlPaymentRepository

Session = Annotated[AsyncSession, Depends(get_session)]


async def get_order_repository(
    session: Annotated[AsyncSession, Depends(get_session)],
) -> SqlOrderRepository:
    return SqlOrderRepository(session)


async def get_payment_repository(
    session: Annotated[AsyncSession, Depends(get_session)],
) -> SqlPaymentRepository:
    return SqlPaymentRepository(session)


async def get_payment_use_cases(
    order_repo: Annotated[SqlOrderRepository, Depends(get_order_repository)],
    payment_repo: Annotated[SqlPaymentRepository, Depends(get_payment_repository)],
) -> PaymentUseCases:
    return PaymentUseCases(
        payment_repository=payment_repo,
        order_repository=order_repo,
    )


def get_bank_api(request: Request) -> BankApiService:
    client = request.app.state.bank_http_client
    return BankApiService(bank_api_url=settings.bank_api_url, http_client=client)
