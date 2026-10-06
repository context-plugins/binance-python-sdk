from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

PortfolioMarginCollateralRateMarketDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _PortfolioMarginCollateralRateMarketDataError:
    def map(self, status_code: int, content: bytes) -> PortfolioMarginCollateralRateMarketDataErrorBody:
        match status_code:
            case 400:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


portfolio_margin_collateral_rate_market_data_error_mapper: Final[
    ErrorMapper[PortfolioMarginCollateralRateMarketDataErrorBody]
] = _PortfolioMarginCollateralRateMarketDataError()
