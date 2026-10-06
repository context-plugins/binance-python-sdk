from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetCrossMarginTransferHistoryUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetCrossMarginTransferHistoryUserDataError:
    def map(self, status_code: int, content: bytes) -> GetCrossMarginTransferHistoryUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_cross_margin_transfer_history_user_data_error_mapper: Final[
    ErrorMapper[GetCrossMarginTransferHistoryUserDataErrorBody]
] = _GetCrossMarginTransferHistoryUserDataError()
