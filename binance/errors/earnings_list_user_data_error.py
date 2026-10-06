from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

EarningsListUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _EarningsListUserDataError:
    def map(self, status_code: int, content: bytes) -> EarningsListUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


earnings_list_user_data_error_mapper: Final[ErrorMapper[EarningsListUserDataErrorBody]] = _EarningsListUserDataError()
