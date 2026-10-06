from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

DepositAssetsIntoTheManagedSubAccountForInvestorMasterAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _DepositAssetsIntoTheManagedSubAccountForInvestorMasterAccountError:
    def map(
        self, status_code: int, content: bytes
    ) -> DepositAssetsIntoTheManagedSubAccountForInvestorMasterAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


deposit_assets_into_the_managed_sub_account_for_investor_master_account_error_mapper: Final[
    ErrorMapper[DepositAssetsIntoTheManagedSubAccountForInvestorMasterAccountErrorBody]
] = _DepositAssetsIntoTheManagedSubAccountForInvestorMasterAccountError()
