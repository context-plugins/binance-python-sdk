from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

BorrowFlexibleLoanBorrowTradeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _BorrowFlexibleLoanBorrowTradeError:
    def map(self, status_code: int, content: bytes) -> BorrowFlexibleLoanBorrowTradeErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


borrow_flexible_loan_borrow_trade_error_mapper: Final[
    ErrorMapper[BorrowFlexibleLoanBorrowTradeErrorBody]
] = _BorrowFlexibleLoanBorrowTradeError()
