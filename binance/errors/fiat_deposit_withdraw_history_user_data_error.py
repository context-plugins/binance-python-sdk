from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

FiatDepositWithdrawHistoryUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _FiatDepositWithdrawHistoryUserDataError:
    def map(self, status_code: int, content: bytes) -> FiatDepositWithdrawHistoryUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


fiat_deposit_withdraw_history_user_data_error_mapper: Final[
    ErrorMapper[FiatDepositWithdrawHistoryUserDataErrorBody]
] = _FiatDepositWithdrawHistoryUserDataError()
