from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

QueryAllOcoUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _QueryAllOcoUserDataError:
    def map(self, status_code: int, content: bytes) -> QueryAllOcoUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


query_all_oco_user_data_error_mapper: Final[ErrorMapper[QueryAllOcoUserDataErrorBody]] = _QueryAllOcoUserDataError()
