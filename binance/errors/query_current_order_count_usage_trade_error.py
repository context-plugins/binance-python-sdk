from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

QueryCurrentOrderCountUsageTradeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _QueryCurrentOrderCountUsageTradeError:
    def map(self, status_code: int, content: bytes) -> QueryCurrentOrderCountUsageTradeErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


query_current_order_count_usage_trade_error_mapper: Final[
    ErrorMapper[QueryCurrentOrderCountUsageTradeErrorBody]
] = _QueryCurrentOrderCountUsageTradeError()
