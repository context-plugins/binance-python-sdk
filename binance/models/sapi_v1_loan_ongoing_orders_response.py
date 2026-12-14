from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_loan_ongoing_orders_response import (
    RowSapiV1LoanOngoingOrdersResponse,
    RowSapiV1LoanOngoingOrdersResponseDict,
)


class SapiV1LoanOngoingOrdersResponse(SdkBaseModel):
    rows: list[RowSapiV1LoanOngoingOrdersResponse]
    total: int


class SapiV1LoanOngoingOrdersResponseDict(TypedDict):
    rows: list[RowSapiV1LoanOngoingOrdersResponseDict]
    total: int
