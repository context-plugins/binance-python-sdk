from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v2_loan_flexible_loanable_data_response import (
    RowSapiV2LoanFlexibleLoanableDataResponse,
    RowSapiV2LoanFlexibleLoanableDataResponseDict,
)


class SapiV2LoanFlexibleLoanableDataResponse(SdkBaseModel):
    rows: list[RowSapiV2LoanFlexibleLoanableDataResponse]
    total: int


class SapiV2LoanFlexibleLoanableDataResponseDict(TypedDict):
    rows: list[RowSapiV2LoanFlexibleLoanableDataResponseDict]
    total: int
