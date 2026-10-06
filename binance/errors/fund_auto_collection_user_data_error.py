from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

FundAutoCollectionUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _FundAutoCollectionUserDataError:
    def map(self, status_code: int, content: bytes) -> FundAutoCollectionUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


fund_auto_collection_user_data_error_mapper: Final[
    ErrorMapper[FundAutoCollectionUserDataErrorBody]
] = _FundAutoCollectionUserDataError()
