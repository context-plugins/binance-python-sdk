from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_loan_vip_ongoing_orders_response import (
    RowSapiV1LoanVipOngoingOrdersResponse,
    RowSapiV1LoanVipOngoingOrdersResponseDict,
)


class SapiV1LoanVipOngoingOrdersResponse(SdkBaseModel):
    rows: list[RowSapiV1LoanVipOngoingOrdersResponse]
    total: int


class SapiV1LoanVipOngoingOrdersResponseDict(TypedDict):
    rows: list[RowSapiV1LoanVipOngoingOrdersResponseDict]
    total: int
