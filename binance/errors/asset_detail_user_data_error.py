from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

AssetDetailUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _AssetDetailUserDataError:
    def map(self, status_code: int, content: bytes) -> AssetDetailUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


asset_detail_user_data_error_mapper: Final[ErrorMapper[AssetDetailUserDataErrorBody]] = _AssetDetailUserDataError()
