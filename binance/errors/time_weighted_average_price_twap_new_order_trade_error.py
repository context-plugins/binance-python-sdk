from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

TimeWeightedAveragePriceTwapNewOrderTradeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _TimeWeightedAveragePriceTwapNewOrderTradeError:
    def map(self, status_code: int, content: bytes) -> TimeWeightedAveragePriceTwapNewOrderTradeErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


time_weighted_average_price_twap_new_order_trade_error_mapper: Final[
    ErrorMapper[TimeWeightedAveragePriceTwapNewOrderTradeErrorBody]
] = _TimeWeightedAveragePriceTwapNewOrderTradeError()
