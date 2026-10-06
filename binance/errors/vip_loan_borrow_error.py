from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

VipLoanBorrowErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _VipLoanBorrowError:
    def map(self, status_code: int, content: bytes) -> VipLoanBorrowErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


vip_loan_borrow_error_mapper: Final[ErrorMapper[VipLoanBorrowErrorBody]] = _VipLoanBorrowError()
