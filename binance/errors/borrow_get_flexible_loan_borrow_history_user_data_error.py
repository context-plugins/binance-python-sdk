from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

BorrowGetFlexibleLoanBorrowHistoryUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _BorrowGetFlexibleLoanBorrowHistoryUserDataError:
    def map(self, status_code: int, content: bytes) -> BorrowGetFlexibleLoanBorrowHistoryUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


borrow_get_flexible_loan_borrow_history_user_data_error_mapper: Final[
    ErrorMapper[BorrowGetFlexibleLoanBorrowHistoryUserDataErrorBody]
] = _BorrowGetFlexibleLoanBorrowHistoryUserDataError()
