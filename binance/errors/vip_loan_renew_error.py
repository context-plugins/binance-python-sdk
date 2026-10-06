from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

VipLoanRenewErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _VipLoanRenewError:
    def map(self, status_code: int, content: bytes) -> VipLoanRenewErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


vip_loan_renew_error_mapper: Final[ErrorMapper[VipLoanRenewErrorBody]] = _VipLoanRenewError()
