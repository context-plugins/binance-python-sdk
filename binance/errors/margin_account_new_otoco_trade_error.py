from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

MarginAccountNewOtocoTradeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _MarginAccountNewOtocoTradeError:
    def map(self, status_code: int, content: bytes) -> MarginAccountNewOtocoTradeErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


margin_account_new_otoco_trade_error_mapper: Final[
    ErrorMapper[MarginAccountNewOtocoTradeErrorBody]
] = _MarginAccountNewOtocoTradeError()
