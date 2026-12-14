from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_margin_borrow_repay_response import (
    RowSapiV1MarginBorrowRepayResponse,
    RowSapiV1MarginBorrowRepayResponseDict,
)


class SapiV1MarginBorrowRepayResponseQueryBorrowRepayRecordsInMarginAccountUserData(SdkBaseModel):
    rows: list[RowSapiV1MarginBorrowRepayResponse]
    total: int


class SapiV1MarginBorrowRepayResponseQueryBorrowRepayRecordsInMarginAccountUserDataDict(TypedDict):
    rows: list[RowSapiV1MarginBorrowRepayResponseDict]
    total: int
