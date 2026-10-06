from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetManagedSubAccountDepositAddressForInvestorMasterAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetManagedSubAccountDepositAddressForInvestorMasterAccountError:
    def map(
        self, status_code: int, content: bytes
    ) -> GetManagedSubAccountDepositAddressForInvestorMasterAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_managed_sub_account_deposit_address_for_investor_master_account_error_mapper: Final[
    ErrorMapper[GetManagedSubAccountDepositAddressForInvestorMasterAccountErrorBody]
] = _GetManagedSubAccountDepositAddressForInvestorMasterAccountError()
