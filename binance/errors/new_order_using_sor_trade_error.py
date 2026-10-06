from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

NewOrderUsingSorTradeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _NewOrderUsingSorTradeError:
    def map(self, status_code: int, content: bytes) -> NewOrderUsingSorTradeErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


new_order_using_sor_trade_error_mapper: Final[
    ErrorMapper[NewOrderUsingSorTradeErrorBody]
] = _NewOrderUsingSorTradeError()
