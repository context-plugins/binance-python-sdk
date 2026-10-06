from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

NewOrderListOtoTradeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _NewOrderListOtoTradeError:
    def map(self, status_code: int, content: bytes) -> NewOrderListOtoTradeErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


new_order_list_oto_trade_error_mapper: Final[ErrorMapper[NewOrderListOtoTradeErrorBody]] = _NewOrderListOtoTradeError()
