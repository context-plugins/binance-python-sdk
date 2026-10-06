from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

MarginTransferForSubAccountForMasterAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _MarginTransferForSubAccountForMasterAccountError:
    def map(self, status_code: int, content: bytes) -> MarginTransferForSubAccountForMasterAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


margin_transfer_for_sub_account_for_master_account_error_mapper: Final[
    ErrorMapper[MarginTransferForSubAccountForMasterAccountErrorBody]
] = _MarginTransferForSubAccountForMasterAccountError()
