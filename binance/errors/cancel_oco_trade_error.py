from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

CancelOcoTradeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _CancelOcoTradeError:
    def map(self, status_code: int, content: bytes) -> CancelOcoTradeErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


cancel_oco_trade_error_mapper: Final[ErrorMapper[CancelOcoTradeErrorBody]] = _CancelOcoTradeError()
