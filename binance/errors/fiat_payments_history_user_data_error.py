from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

FiatPaymentsHistoryUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _FiatPaymentsHistoryUserDataError:
    def map(self, status_code: int, content: bytes) -> FiatPaymentsHistoryUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


fiat_payments_history_user_data_error_mapper: Final[
    ErrorMapper[FiatPaymentsHistoryUserDataErrorBody]
] = _FiatPaymentsHistoryUserDataError()
