from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

EnableOptionsForSubAccountForMasterAccountUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _EnableOptionsForSubAccountForMasterAccountUserDataError:
    def map(self, status_code: int, content: bytes) -> EnableOptionsForSubAccountForMasterAccountUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


enable_options_for_sub_account_for_master_account_user_data_error_mapper: Final[
    ErrorMapper[EnableOptionsForSubAccountForMasterAccountUserDataErrorBody]
] = _EnableOptionsForSubAccountForMasterAccountUserDataError()
