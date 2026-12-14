from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_loan_ltv_adjustment_history_response import (
    RowSapiV1LoanLtvAdjustmentHistoryResponse,
    RowSapiV1LoanLtvAdjustmentHistoryResponseDict,
)


class SapiV1LoanLtvAdjustmentHistoryResponse(SdkBaseModel):
    rows: list[RowSapiV1LoanLtvAdjustmentHistoryResponse]
    total: int


class SapiV1LoanLtvAdjustmentHistoryResponseDict(TypedDict):
    rows: list[RowSapiV1LoanLtvAdjustmentHistoryResponseDict]
    total: int
