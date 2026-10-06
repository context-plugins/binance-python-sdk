from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

TransferToMasterForSubAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _TransferToMasterForSubAccountError:
    def map(self, status_code: int, content: bytes) -> TransferToMasterForSubAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


transfer_to_master_for_sub_account_error_mapper: Final[
    ErrorMapper[TransferToMasterForSubAccountErrorBody]
] = _TransferToMasterForSubAccountError()
