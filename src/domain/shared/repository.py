from typing import Protocol, TypeVar

T = TypeVar("T")


class Repository(Protocol[T]):
    """Базовый протокол репозитория: получение по id и сохранение."""

    async def get_by_id(self, id: int) -> T | None: ...

    async def save(self, entity: T) -> None: ...
