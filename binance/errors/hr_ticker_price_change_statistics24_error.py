from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

HrTickerPriceChangeStatistics24ErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _HrTickerPriceChangeStatistics24Error:
    def map(self, status_code: int, content: bytes) -> HrTickerPriceChangeStatistics24ErrorBody:
        match status_code:
            case 400:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


hr_ticker_price_change_statistics24_error_mapper: Final[
    ErrorMapper[HrTickerPriceChangeStatistics24ErrorBody]
] = _HrTickerPriceChangeStatistics24Error()
