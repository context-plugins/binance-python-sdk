from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMargin(str, Enum):
    MARGIN = "MARGIN"
    ISOLATED = "ISOLATED"

    __str__ = str.__str__


TypeMarginOrStr: TypeAlias = Annotated[TypeMargin | str, open_enum_validator(TypeMargin)]
