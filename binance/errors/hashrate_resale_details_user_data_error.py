from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

HashrateResaleDetailsUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _HashrateResaleDetailsUserDataError:
    def map(self, status_code: int, content: bytes) -> HashrateResaleDetailsUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


hashrate_resale_details_user_data_error_mapper: Final[
    ErrorMapper[HashrateResaleDetailsUserDataErrorBody]
] = _HashrateResaleDetailsUserDataError()
