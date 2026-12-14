from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_loan_vip_repay_history_response import (
    RowSapiV1LoanVipRepayHistoryResponse,
    RowSapiV1LoanVipRepayHistoryResponseDict,
)


class SapiV1LoanVipRepayHistoryResponse(SdkBaseModel):
    rows: list[RowSapiV1LoanVipRepayHistoryResponse]
    total: int


class SapiV1LoanVipRepayHistoryResponseDict(TypedDict):
    rows: list[RowSapiV1LoanVipRepayHistoryResponseDict]
    total: int
