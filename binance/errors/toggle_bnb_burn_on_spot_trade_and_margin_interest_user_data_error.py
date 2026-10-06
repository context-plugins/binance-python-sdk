from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ToggleBnbBurnOnSpotTradeAndMarginInterestUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ToggleBnbBurnOnSpotTradeAndMarginInterestUserDataError:
    def map(self, status_code: int, content: bytes) -> ToggleBnbBurnOnSpotTradeAndMarginInterestUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


toggle_bnb_burn_on_spot_trade_and_margin_interest_user_data_error_mapper: Final[
    ErrorMapper[ToggleBnbBurnOnSpotTradeAndMarginInterestUserDataErrorBody]
] = _ToggleBnbBurnOnSpotTradeAndMarginInterestUserDataError()
