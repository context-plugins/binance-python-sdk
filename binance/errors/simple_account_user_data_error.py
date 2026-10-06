from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

SimpleAccountUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _SimpleAccountUserDataError:
    def map(self, status_code: int, content: bytes) -> SimpleAccountUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


simple_account_user_data_error_mapper: Final[
    ErrorMapper[SimpleAccountUserDataErrorBody]
] = _SimpleAccountUserDataError()
