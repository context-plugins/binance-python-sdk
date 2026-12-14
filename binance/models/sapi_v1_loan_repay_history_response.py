from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_loan_repay_history_response import (
    RowSapiV1LoanRepayHistoryResponse,
    RowSapiV1LoanRepayHistoryResponseDict,
)


class SapiV1LoanRepayHistoryResponse(SdkBaseModel):
    rows: list[RowSapiV1LoanRepayHistoryResponse]
    total: int


class SapiV1LoanRepayHistoryResponseDict(TypedDict):
    rows: list[RowSapiV1LoanRepayHistoryResponseDict]
    total: int
