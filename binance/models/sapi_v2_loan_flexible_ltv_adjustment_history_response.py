from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v2_loan_flexible_ltv_adjustment_history_response import (
    RowSapiV2LoanFlexibleLtvAdjustmentHistoryResponse,
    RowSapiV2LoanFlexibleLtvAdjustmentHistoryResponseDict,
)


class SapiV2LoanFlexibleLtvAdjustmentHistoryResponse(SdkBaseModel):
    rows: list[RowSapiV2LoanFlexibleLtvAdjustmentHistoryResponse]
    total: int


class SapiV2LoanFlexibleLtvAdjustmentHistoryResponseDict(TypedDict):
    rows: list[RowSapiV2LoanFlexibleLtvAdjustmentHistoryResponseDict]
    total: int
