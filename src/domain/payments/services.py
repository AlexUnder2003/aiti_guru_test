from httpx import AsyncClient

from core.config import settings
from domain.payments.entity import AcquiringPayment
from domain.payments.exceptions import PaymentNotFoundException
from domain.shared.exceptions import ServerErrorException, ValidationException


class BankApiService:
    def __init__(self, bank_api_url: str, http_client: AsyncClient):
        self.bank_api_url = bank_api_url
        self.http_client = http_client

    async def add_payment(self, payment: AcquiringPayment) -> object:
        response = await self.http_client.post(
            f"{self.bank_api_url}/acquiring_start/",
            json=payment.model_dump(mode="json"),
        )
        if response.status_code != 200:
            if response.status_code == 400:
                raise ValidationException("Failed to add payment")
            elif response.status_code == 404:
                raise PaymentNotFoundException("Payment not found")
            else:
                raise ServerErrorException("Failed to add payment")
        return response.json()

    async def check_payment(self, payment: AcquiringPayment) -> object:
        response = await self.http_client.post(
            f"{self.bank_api_url}/acquiring_check/{payment.bank_payment_id}",
        )
        if response.status_code != 200:
            if response.status_code == 400:
                raise ValidationException("Failed to check payment")
            elif response.status_code == 404:
                raise PaymentNotFoundException("Payment not found")
            else:
                raise ServerErrorException("Failed to check payment")
        return response.json()


def get_bank_api_service() -> BankApiService:
    return BankApiService(
        bank_api_url=settings.bank_api_url,
        http_client=AsyncClient(),
    )
