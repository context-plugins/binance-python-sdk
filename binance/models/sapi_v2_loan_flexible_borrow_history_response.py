from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v2_loan_flexible_borrow_history_response import (
    RowSapiV2LoanFlexibleBorrowHistoryResponse,
    RowSapiV2LoanFlexibleBorrowHistoryResponseDict,
)


class SapiV2LoanFlexibleBorrowHistoryResponse(SdkBaseModel):
    total: int
    rows: list[RowSapiV2LoanFlexibleBorrowHistoryResponse]


class SapiV2LoanFlexibleBorrowHistoryResponseDict(TypedDict):
    total: int
    rows: list[RowSapiV2LoanFlexibleBorrowHistoryResponseDict]
