from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_loan_collateral_data_response import (
    RowSapiV1LoanCollateralDataResponse,
    RowSapiV1LoanCollateralDataResponseDict,
)


class SapiV1LoanCollateralDataResponse(SdkBaseModel):
    rows: list[RowSapiV1LoanCollateralDataResponse]
    total: int


class SapiV1LoanCollateralDataResponseDict(TypedDict):
    rows: list[RowSapiV1LoanCollateralDataResponseDict]
    total: int
