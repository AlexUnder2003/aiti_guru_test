from enum import Enum


class PaymentType(Enum):
    CASH = "cash"
    ACQUIRING = "acquiring"


class PaymentStatus(Enum):
    COMPLETED = "completed"
    REFUNDED = "refunded"
