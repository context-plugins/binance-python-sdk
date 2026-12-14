from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_loan_vip_loanable_data_response import (
    RowSapiV1LoanVipLoanableDataResponse,
    RowSapiV1LoanVipLoanableDataResponseDict,
)


class SapiV1LoanVipLoanableDataResponse(SdkBaseModel):
    total: int
    rows: list[RowSapiV1LoanVipLoanableDataResponse]


class SapiV1LoanVipLoanableDataResponseDict(TypedDict):
    total: int
    rows: list[RowSapiV1LoanVipLoanableDataResponseDict]
