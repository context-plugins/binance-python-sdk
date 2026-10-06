from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

UniversalTransferHistoryForMasterAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _UniversalTransferHistoryForMasterAccountError:
    def map(self, status_code: int, content: bytes) -> UniversalTransferHistoryForMasterAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


universal_transfer_history_for_master_account_error_mapper: Final[
    ErrorMapper[UniversalTransferHistoryForMasterAccountErrorBody]
] = _UniversalTransferHistoryForMasterAccountError()
