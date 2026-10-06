from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

QueryCurrentAlgoOpenOrdersErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _QueryCurrentAlgoOpenOrdersError:
    def map(self, status_code: int, content: bytes) -> QueryCurrentAlgoOpenOrdersErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


query_current_algo_open_orders_error_mapper: Final[
    ErrorMapper[QueryCurrentAlgoOpenOrdersErrorBody]
] = _QueryCurrentAlgoOpenOrdersError()
