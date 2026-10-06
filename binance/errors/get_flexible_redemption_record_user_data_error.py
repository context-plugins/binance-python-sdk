from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetFlexibleRedemptionRecordUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetFlexibleRedemptionRecordUserDataError:
    def map(self, status_code: int, content: bytes) -> GetFlexibleRedemptionRecordUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_flexible_redemption_record_user_data_error_mapper: Final[
    ErrorMapper[GetFlexibleRedemptionRecordUserDataErrorBody]
] = _GetFlexibleRedemptionRecordUserDataError()
