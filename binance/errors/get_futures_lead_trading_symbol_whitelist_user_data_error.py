from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetFuturesLeadTradingSymbolWhitelistUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetFuturesLeadTradingSymbolWhitelistUserDataError:
    def map(self, status_code: int, content: bytes) -> GetFuturesLeadTradingSymbolWhitelistUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_futures_lead_trading_symbol_whitelist_user_data_error_mapper: Final[
    ErrorMapper[GetFuturesLeadTradingSymbolWhitelistUserDataErrorBody]
] = _GetFuturesLeadTradingSymbolWhitelistUserDataError()
