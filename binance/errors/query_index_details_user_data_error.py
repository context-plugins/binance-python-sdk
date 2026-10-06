from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

QueryIndexDetailsUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _QueryIndexDetailsUserDataError:
    def map(self, status_code: int, content: bytes) -> QueryIndexDetailsUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


query_index_details_user_data_error_mapper: Final[
    ErrorMapper[QueryIndexDetailsUserDataErrorBody]
] = _QueryIndexDetailsUserDataError()
