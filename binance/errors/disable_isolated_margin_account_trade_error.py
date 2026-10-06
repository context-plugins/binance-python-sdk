from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

DisableIsolatedMarginAccountTradeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _DisableIsolatedMarginAccountTradeError:
    def map(self, status_code: int, content: bytes) -> DisableIsolatedMarginAccountTradeErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


disable_isolated_margin_account_trade_error_mapper: Final[
    ErrorMapper[DisableIsolatedMarginAccountTradeErrorBody]
] = _DisableIsolatedMarginAccountTradeError()
