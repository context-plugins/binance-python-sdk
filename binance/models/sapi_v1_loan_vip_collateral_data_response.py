from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_loan_vip_collateral_data_response import (
    RowSapiV1LoanVipCollateralDataResponse,
    RowSapiV1LoanVipCollateralDataResponseDict,
)


class SapiV1LoanVipCollateralDataResponse(SdkBaseModel):
    rows: list[RowSapiV1LoanVipCollateralDataResponse]
    total: int


class SapiV1LoanVipCollateralDataResponseDict(TypedDict):
    rows: list[RowSapiV1LoanVipCollateralDataResponseDict]
    total: int
