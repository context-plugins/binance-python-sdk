from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_loan_borrow_history_response import (
    RowSapiV1LoanBorrowHistoryResponse,
    RowSapiV1LoanBorrowHistoryResponseDict,
)


class SapiV1LoanBorrowHistoryResponse(SdkBaseModel):
    rows: list[RowSapiV1LoanBorrowHistoryResponse]
    total: int


class SapiV1LoanBorrowHistoryResponseDict(TypedDict):
    rows: list[RowSapiV1LoanBorrowHistoryResponseDict]
    total: int
