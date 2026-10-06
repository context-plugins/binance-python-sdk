from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

MarginAccountCancelAllOpenOrdersOnASymbolTradeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _MarginAccountCancelAllOpenOrdersOnASymbolTradeError:
    def map(self, status_code: int, content: bytes) -> MarginAccountCancelAllOpenOrdersOnASymbolTradeErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


margin_account_cancel_all_open_orders_on_a_symbol_trade_error_mapper: Final[
    ErrorMapper[MarginAccountCancelAllOpenOrdersOnASymbolTradeErrorBody]
] = _MarginAccountCancelAllOpenOrdersOnASymbolTradeError()
