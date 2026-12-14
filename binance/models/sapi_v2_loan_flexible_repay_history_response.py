from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v2_loan_flexible_repay_history_response import (
    RowSapiV2LoanFlexibleRepayHistoryResponse,
    RowSapiV2LoanFlexibleRepayHistoryResponseDict,
)


class SapiV2LoanFlexibleRepayHistoryResponse(SdkBaseModel):
    rows: list[RowSapiV2LoanFlexibleRepayHistoryResponse]
    total: int


class SapiV2LoanFlexibleRepayHistoryResponseDict(TypedDict):
    rows: list[RowSapiV2LoanFlexibleRepayHistoryResponseDict]
    total: int
