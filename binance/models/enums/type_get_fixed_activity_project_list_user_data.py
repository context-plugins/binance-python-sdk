from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGetFixedActivityProjectListUserData(str, Enum):
    ACTIVITY = "ACTIVITY"
    CUSTOMIZED_FIXED = "CUSTOMIZED_FIXED"

    __str__ = str.__str__


TypeGetFixedActivityProjectListUserDataOrStr: TypeAlias = Annotated[
    TypeGetFixedActivityProjectListUserData | str, open_enum_validator(TypeGetFixedActivityProjectListUserData)
]
