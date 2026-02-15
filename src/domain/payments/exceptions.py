from domain.shared.exceptions import NotFoundException, ValidationException


class PaymentAmountExceedsOrderTotalException(ValidationException):
    pass


class PaymentAlreadyRefundedException(ValidationException):
    pass


class PaymentNotFoundException(NotFoundException):
    pass


class OrderNotFoundException(NotFoundException):
    pass
