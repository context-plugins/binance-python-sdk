from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetApiKeyPermissionUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetApiKeyPermissionUserDataError:
    def map(self, status_code: int, content: bytes) -> GetApiKeyPermissionUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_api_key_permission_user_data_error_mapper: Final[
    ErrorMapper[GetApiKeyPermissionUserDataErrorBody]
] = _GetApiKeyPermissionUserDataError()
