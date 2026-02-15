from domain.shared.exceptions import NotFoundException, ValidationException


class PaymentAmountExceedsTotalPriceException(ValidationException):
    pass


class OrderAlreadyPaidException(ValidationException):
    pass


class OrderNotFoundException(NotFoundException):
    pass
