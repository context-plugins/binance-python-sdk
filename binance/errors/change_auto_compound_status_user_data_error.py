from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ChangeAutoCompoundStatusUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ChangeAutoCompoundStatusUserDataError:
    def map(self, status_code: int, content: bytes) -> ChangeAutoCompoundStatusUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


change_auto_compound_status_user_data_error_mapper: Final[
    ErrorMapper[ChangeAutoCompoundStatusUserDataErrorBody]
] = _ChangeAutoCompoundStatusUserDataError()
