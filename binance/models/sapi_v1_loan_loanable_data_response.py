from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_loan_loanable_data_response import (
    RowSapiV1LoanLoanableDataResponse,
    RowSapiV1LoanLoanableDataResponseDict,
)


class SapiV1LoanLoanableDataResponse(SdkBaseModel):
    rows: list[RowSapiV1LoanLoanableDataResponse]
    total: int


class SapiV1LoanLoanableDataResponseDict(TypedDict):
    rows: list[RowSapiV1LoanLoanableDataResponseDict]
    total: int
