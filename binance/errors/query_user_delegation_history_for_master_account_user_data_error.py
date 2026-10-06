from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

QueryUserDelegationHistoryForMasterAccountUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _QueryUserDelegationHistoryForMasterAccountUserDataError:
    def map(self, status_code: int, content: bytes) -> QueryUserDelegationHistoryForMasterAccountUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


query_user_delegation_history_for_master_account_user_data_error_mapper: Final[
    ErrorMapper[QueryUserDelegationHistoryForMasterAccountUserDataErrorBody]
] = _QueryUserDelegationHistoryForMasterAccountUserDataError()
