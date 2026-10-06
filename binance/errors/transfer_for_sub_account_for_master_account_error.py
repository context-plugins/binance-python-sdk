from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

TransferForSubAccountForMasterAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _TransferForSubAccountForMasterAccountError:
    def map(self, status_code: int, content: bytes) -> TransferForSubAccountForMasterAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


transfer_for_sub_account_for_master_account_error_mapper: Final[
    ErrorMapper[TransferForSubAccountForMasterAccountErrorBody]
] = _TransferForSubAccountForMasterAccountError()
