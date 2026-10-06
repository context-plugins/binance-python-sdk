from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

QueryBorrowRepayRecordsInMarginAccountUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _QueryBorrowRepayRecordsInMarginAccountUserDataError:
    def map(self, status_code: int, content: bytes) -> QueryBorrowRepayRecordsInMarginAccountUserDataErrorBody:
        match status_code:
            case 400:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


query_borrow_repay_records_in_margin_account_user_data_error_mapper: Final[
    ErrorMapper[QueryBorrowRepayRecordsInMarginAccountUserDataErrorBody]
] = _QueryBorrowRepayRecordsInMarginAccountUserDataError()
