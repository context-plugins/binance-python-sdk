from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

WithdrawUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _WithdrawUserDataError:
    def map(self, status_code: int, content: bytes) -> WithdrawUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


withdraw_user_data_error_mapper: Final[ErrorMapper[WithdrawUserDataErrorBody]] = _WithdrawUserDataError()
