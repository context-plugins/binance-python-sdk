from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDailyAccountSnapshotUserData(str, Enum):
    SPOT = "SPOT"
    MARGIN = "MARGIN"
    FUTURES = "FUTURES"

    __str__ = str.__str__


TypeDailyAccountSnapshotUserDataOrStr: TypeAlias = Annotated[
    TypeDailyAccountSnapshotUserData | str, open_enum_validator(TypeDailyAccountSnapshotUserData)
]
