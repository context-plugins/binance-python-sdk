from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_loan_vip_request_data_response import (
    RowSapiV1LoanVipRequestDataResponse,
    RowSapiV1LoanVipRequestDataResponseDict,
)


class SapiV1LoanVipRequestDataResponse(SdkBaseModel):
    total: int
    rows: list[RowSapiV1LoanVipRequestDataResponse]


class SapiV1LoanVipRequestDataResponseDict(TypedDict):
    total: int
    rows: list[RowSapiV1LoanVipRequestDataResponseDict]
