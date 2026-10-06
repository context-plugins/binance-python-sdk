from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

DetailOnSubAccountSFuturesAccountForMasterAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _DetailOnSubAccountSFuturesAccountForMasterAccountError:
    def map(self, status_code: int, content: bytes) -> DetailOnSubAccountSFuturesAccountForMasterAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


detail_on_sub_account_s_futures_account_for_master_account_error_mapper: Final[
    ErrorMapper[DetailOnSubAccountSFuturesAccountForMasterAccountErrorBody]
] = _DetailOnSubAccountSFuturesAccountForMasterAccountError()
