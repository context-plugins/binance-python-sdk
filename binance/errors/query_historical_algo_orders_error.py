from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

QueryHistoricalAlgoOrdersErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _QueryHistoricalAlgoOrdersError:
    def map(self, status_code: int, content: bytes) -> QueryHistoricalAlgoOrdersErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


query_historical_algo_orders_error_mapper: Final[
    ErrorMapper[QueryHistoricalAlgoOrdersErrorBody]
] = _QueryHistoricalAlgoOrdersError()
