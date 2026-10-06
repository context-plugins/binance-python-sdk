from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetTargetAssetRoiDataUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetTargetAssetRoiDataUserDataError:
    def map(self, status_code: int, content: bytes) -> GetTargetAssetRoiDataUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_target_asset_roi_data_user_data_error_mapper: Final[
    ErrorMapper[GetTargetAssetRoiDataUserDataErrorBody]
] = _GetTargetAssetRoiDataUserDataError()
