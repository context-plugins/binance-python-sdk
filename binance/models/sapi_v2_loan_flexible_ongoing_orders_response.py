from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v2_loan_flexible_ongoing_orders_response import (
    RowSapiV2LoanFlexibleOngoingOrdersResponse,
    RowSapiV2LoanFlexibleOngoingOrdersResponseDict,
)


class SapiV2LoanFlexibleOngoingOrdersResponse(SdkBaseModel):
    total: int
    rows: list[RowSapiV2LoanFlexibleOngoingOrdersResponse]


class SapiV2LoanFlexibleOngoingOrdersResponseDict(TypedDict):
    total: int
    rows: list[RowSapiV2LoanFlexibleOngoingOrdersResponseDict]
