from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_margin_exchange_small_liability_history_response import (
    RowSapiV1MarginExchangeSmallLiabilityHistoryResponse,
    RowSapiV1MarginExchangeSmallLiabilityHistoryResponseDict,
)


class SapiV1MarginExchangeSmallLiabilityHistoryResponse(SdkBaseModel):
    total: int
    rows: list[RowSapiV1MarginExchangeSmallLiabilityHistoryResponse]


class SapiV1MarginExchangeSmallLiabilityHistoryResponseDict(TypedDict):
    total: int
    rows: list[RowSapiV1MarginExchangeSmallLiabilityHistoryResponseDict]
