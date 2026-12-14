from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountTypeQueryConvertTransferUserData(str, Enum):
    MAIN = "MAIN"
    CARD = "CARD"

    __str__ = str.__str__


AccountTypeQueryConvertTransferUserDataOrStr: TypeAlias = Annotated[
    AccountTypeQueryConvertTransferUserData | str, open_enum_validator(AccountTypeQueryConvertTransferUserData)
]
