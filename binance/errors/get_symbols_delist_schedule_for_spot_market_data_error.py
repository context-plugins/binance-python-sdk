from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetSymbolsDelistScheduleForSpotMarketDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetSymbolsDelistScheduleForSpotMarketDataError:
    def map(self, status_code: int, content: bytes) -> GetSymbolsDelistScheduleForSpotMarketDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_symbols_delist_schedule_for_spot_market_data_error_mapper: Final[
    ErrorMapper[GetSymbolsDelistScheduleForSpotMarketDataErrorBody]
] = _GetSymbolsDelistScheduleForSpotMarketDataError()
