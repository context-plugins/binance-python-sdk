from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

SubAccountDepositHistoryForMasterAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _SubAccountDepositHistoryForMasterAccountError:
    def map(self, status_code: int, content: bytes) -> SubAccountDepositHistoryForMasterAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


sub_account_deposit_history_for_master_account_error_mapper: Final[
    ErrorMapper[SubAccountDepositHistoryForMasterAccountErrorBody]
] = _SubAccountDepositHistoryForMasterAccountError()
