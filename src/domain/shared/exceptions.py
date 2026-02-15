class DomainException(Exception):
    pass


class ValidationException(DomainException):
    pass


class NotFoundException(DomainException):
    pass


class ConflictException(DomainException):
    pass


class ForbiddenException(DomainException):
    pass


class ServerErrorException(DomainException):
    pass
