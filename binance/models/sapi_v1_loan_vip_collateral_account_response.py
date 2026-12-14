from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_loan_vip_collateral_account_response import (
    RowSapiV1LoanVipCollateralAccountResponse,
    RowSapiV1LoanVipCollateralAccountResponseDict,
)


class SapiV1LoanVipCollateralAccountResponse(SdkBaseModel):
    rows: list[RowSapiV1LoanVipCollateralAccountResponse]
    total: int


class SapiV1LoanVipCollateralAccountResponseDict(TypedDict):
    rows: list[RowSapiV1LoanVipCollateralAccountResponseDict]
    total: int
