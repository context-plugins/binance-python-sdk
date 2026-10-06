from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

MarginAccountBorrowRepayMarginErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _MarginAccountBorrowRepayMarginError:
    def map(self, status_code: int, content: bytes) -> MarginAccountBorrowRepayMarginErrorBody:
        match status_code:
            case 400:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


margin_account_borrow_repay_margin_error_mapper: Final[
    ErrorMapper[MarginAccountBorrowRepayMarginErrorBody]
] = _MarginAccountBorrowRepayMarginError()
