from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ManagedSubAccountAssetDetailsForInvestorMasterAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ManagedSubAccountAssetDetailsForInvestorMasterAccountError:
    def map(self, status_code: int, content: bytes) -> ManagedSubAccountAssetDetailsForInvestorMasterAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


managed_sub_account_asset_details_for_investor_master_account_error_mapper: Final[
    ErrorMapper[ManagedSubAccountAssetDetailsForInvestorMasterAccountErrorBody]
] = _ManagedSubAccountAssetDetailsForInvestorMasterAccountError()
