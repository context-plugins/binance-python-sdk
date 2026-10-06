from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

QuerySubscriptionRecordUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _QuerySubscriptionRecordUserDataError:
    def map(self, status_code: int, content: bytes) -> QuerySubscriptionRecordUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


query_subscription_record_user_data_error_mapper: Final[
    ErrorMapper[QuerySubscriptionRecordUserDataErrorBody]
] = _QuerySubscriptionRecordUserDataError()
