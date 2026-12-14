from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlanTypeQuerySubscriptionTransactionHistory(str, Enum):
    SINGLE = "SINGLE"
    PORTFOLIO = "PORTFOLIO"
    INDEX = "INDEX"
    ALL = "ALL"

    __str__ = str.__str__


PlanTypeQuerySubscriptionTransactionHistoryOrStr: TypeAlias = Annotated[
    PlanTypeQuerySubscriptionTransactionHistory | str, open_enum_validator(PlanTypeQuerySubscriptionTransactionHistory)
]
