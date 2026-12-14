from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGetCrossMarginTransferHistoryUserData(str, Enum):
    ROLL_IN = "ROLL_IN"
    ROLL_OUT = "ROLL_OUT"

    __str__ = str.__str__


TypeGetCrossMarginTransferHistoryUserDataOrStr: TypeAlias = Annotated[
    TypeGetCrossMarginTransferHistoryUserData | str, open_enum_validator(TypeGetCrossMarginTransferHistoryUserData)
]
