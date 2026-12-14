from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_margin_interest_history_response import (
    RowSapiV1MarginInterestHistoryResponse,
    RowSapiV1MarginInterestHistoryResponseDict,
)


class SapiV1MarginInterestHistoryResponse(SdkBaseModel):
    rows: list[RowSapiV1MarginInterestHistoryResponse]
    total: int


class SapiV1MarginInterestHistoryResponseDict(TypedDict):
    rows: list[RowSapiV1MarginInterestHistoryResponseDict]
    total: int
