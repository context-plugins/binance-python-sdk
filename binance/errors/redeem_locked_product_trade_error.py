from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

RedeemLockedProductTradeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _RedeemLockedProductTradeError:
    def map(self, status_code: int, content: bytes) -> RedeemLockedProductTradeErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


redeem_locked_product_trade_error_mapper: Final[
    ErrorMapper[RedeemLockedProductTradeErrorBody]
] = _RedeemLockedProductTradeError()
