from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetPayTradeHistoryUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetPayTradeHistoryUserDataError:
    def map(self, status_code: int, content: bytes) -> GetPayTradeHistoryUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_pay_trade_history_user_data_error_mapper: Final[
    ErrorMapper[GetPayTradeHistoryUserDataErrorBody]
] = _GetPayTradeHistoryUserDataError()
