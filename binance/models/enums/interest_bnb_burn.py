from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InterestBnbBurn(str, Enum):
    TRUE = "true"
    FALSE = "false"

    __str__ = str.__str__


InterestBnbBurnOrStr: TypeAlias = Annotated[InterestBnbBurn | str, open_enum_validator(InterestBnbBurn)]
