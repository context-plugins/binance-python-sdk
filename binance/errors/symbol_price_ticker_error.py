from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

SymbolPriceTickerErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _SymbolPriceTickerError:
    def map(self, status_code: int, content: bytes) -> SymbolPriceTickerErrorBody:
        match status_code:
            case 400:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


symbol_price_ticker_error_mapper: Final[ErrorMapper[SymbolPriceTickerErrorBody]] = _SymbolPriceTickerError()
