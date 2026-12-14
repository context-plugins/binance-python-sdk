from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v2_loan_flexible_collateral_data_response import (
    RowSapiV2LoanFlexibleCollateralDataResponse,
    RowSapiV2LoanFlexibleCollateralDataResponseDict,
)


class SapiV2LoanFlexibleCollateralDataResponse(SdkBaseModel):
    rows: list[RowSapiV2LoanFlexibleCollateralDataResponse]
    total: int


class SapiV2LoanFlexibleCollateralDataResponseDict(TypedDict):
    rows: list[RowSapiV2LoanFlexibleCollateralDataResponseDict]
    total: int
