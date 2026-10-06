from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

DetailOnSubAccountSMarginAccountForMasterAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _DetailOnSubAccountSMarginAccountForMasterAccountError:
    def map(self, status_code: int, content: bytes) -> DetailOnSubAccountSMarginAccountForMasterAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


detail_on_sub_account_s_margin_account_for_master_account_error_mapper: Final[
    ErrorMapper[DetailOnSubAccountSMarginAccountForMasterAccountErrorBody]
] = _DetailOnSubAccountSMarginAccountForMasterAccountError()
