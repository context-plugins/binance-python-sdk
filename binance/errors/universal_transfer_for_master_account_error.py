from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

UniversalTransferForMasterAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _UniversalTransferForMasterAccountError:
    def map(self, status_code: int, content: bytes) -> UniversalTransferForMasterAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


universal_transfer_for_master_account_error_mapper: Final[
    ErrorMapper[UniversalTransferForMasterAccountErrorBody]
] = _UniversalTransferForMasterAccountError()
