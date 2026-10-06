from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetC2CTradeHistoryUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetC2CTradeHistoryUserDataError:
    def map(self, status_code: int, content: bytes) -> GetC2CTradeHistoryUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_c2_c_trade_history_user_data_error_mapper: Final[
    ErrorMapper[GetC2CTradeHistoryUserDataErrorBody]
] = _GetC2CTradeHistoryUserDataError()
