from fastapi import Request, status
from fastapi.responses import JSONResponse

from domain.shared.exceptions import (
    ConflictException,
    DomainException,
    ForbiddenException,
    NotFoundException,
    ServerErrorException,
    ValidationException,
)


async def not_found_handler(
    _request: Request, exc: NotFoundException
) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": str(exc) or "Resource not found"},
    )


async def validation_handler(
    _request: Request, exc: ValidationException
) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"detail": str(exc) or "Validation error"},
    )


async def conflict_handler(_request: Request, exc: ConflictException) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"detail": str(exc) or "Conflict"},
    )


async def forbidden_handler(
    _request: Request, exc: ForbiddenException
) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_403_FORBIDDEN,
        content={"detail": str(exc) or "Forbidden"},
    )


async def server_error_handler(
    _request: Request, exc: ServerErrorException
) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": str(exc) or "Internal server error"},
    )


async def domain_handler(_request: Request, exc: DomainException) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": str(exc) or "Internal server error"},
    )


def register_exception_handlers(app) -> None:
    app.add_exception_handler(NotFoundException, not_found_handler)
    app.add_exception_handler(ValidationException, validation_handler)
    app.add_exception_handler(ConflictException, conflict_handler)
    app.add_exception_handler(ForbiddenException, forbidden_handler)
    app.add_exception_handler(ServerErrorException, server_error_handler)
    app.add_exception_handler(DomainException, domain_handler)
