from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SideEffectTypeWithoutAutorepay(str, Enum):
    NO_SIDE_EFFECT = "NO_SIDE_EFFECT"
    MARGIN_BUY = "MARGIN_BUY"

    __str__ = str.__str__


SideEffectTypeWithoutAutorepayOrStr: TypeAlias = Annotated[
    SideEffectTypeWithoutAutorepay | str, open_enum_validator(SideEffectTypeWithoutAutorepay)
]
