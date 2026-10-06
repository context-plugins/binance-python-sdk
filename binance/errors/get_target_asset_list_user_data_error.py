from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetTargetAssetListUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetTargetAssetListUserDataError:
    def map(self, status_code: int, content: bytes) -> GetTargetAssetListUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_target_asset_list_user_data_error_mapper: Final[
    ErrorMapper[GetTargetAssetListUserDataErrorBody]
] = _GetTargetAssetListUserDataError()
