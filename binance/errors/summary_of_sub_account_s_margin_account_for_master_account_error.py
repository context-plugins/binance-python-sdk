from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

SummaryOfSubAccountSMarginAccountForMasterAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _SummaryOfSubAccountSMarginAccountForMasterAccountError:
    def map(self, status_code: int, content: bytes) -> SummaryOfSubAccountSMarginAccountForMasterAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


summary_of_sub_account_s_margin_account_for_master_account_error_mapper: Final[
    ErrorMapper[SummaryOfSubAccountSMarginAccountForMasterAccountErrorBody]
] = _SummaryOfSubAccountSMarginAccountForMasterAccountError()
