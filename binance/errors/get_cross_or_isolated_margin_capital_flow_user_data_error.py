from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetCrossOrIsolatedMarginCapitalFlowUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetCrossOrIsolatedMarginCapitalFlowUserDataError:
    def map(self, status_code: int, content: bytes) -> GetCrossOrIsolatedMarginCapitalFlowUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_cross_or_isolated_margin_capital_flow_user_data_error_mapper: Final[
    ErrorMapper[GetCrossOrIsolatedMarginCapitalFlowUserDataErrorBody]
] = _GetCrossOrIsolatedMarginCapitalFlowUserDataError()
