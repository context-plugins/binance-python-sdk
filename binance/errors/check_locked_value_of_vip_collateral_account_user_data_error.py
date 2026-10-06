from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

CheckLockedValueOfVipCollateralAccountUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _CheckLockedValueOfVipCollateralAccountUserDataError:
    def map(self, status_code: int, content: bytes) -> CheckLockedValueOfVipCollateralAccountUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


check_locked_value_of_vip_collateral_account_user_data_error_mapper: Final[
    ErrorMapper[CheckLockedValueOfVipCollateralAccountUserDataErrorBody]
] = _CheckLockedValueOfVipCollateralAccountUserDataError()
