from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusChangePlanStatus(str, Enum):
    ONGOING = "ONGOING"
    PAUSED = "PAUSED"
    REMOVED = "REMOVED"

    __str__ = str.__str__


StatusChangePlanStatusOrStr: TypeAlias = Annotated[
    StatusChangePlanStatus | str, open_enum_validator(StatusChangePlanStatus)
]
