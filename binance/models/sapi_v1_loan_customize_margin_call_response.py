from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_loan_customize_margin_call_response import (
    RowSapiV1LoanCustomizeMarginCallResponse,
    RowSapiV1LoanCustomizeMarginCallResponseDict,
)


class SapiV1LoanCustomizeMarginCallResponse(SdkBaseModel):
    rows: list[RowSapiV1LoanCustomizeMarginCallResponse]
    total: int


class SapiV1LoanCustomizeMarginCallResponseDict(TypedDict):
    rows: list[RowSapiV1LoanCustomizeMarginCallResponseDict]
    total: int
