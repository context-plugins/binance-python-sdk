from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_simple_earn_flexible_history_rate_history_response import (
    RowSapiV1SimpleEarnFlexibleHistoryRateHistoryResponse,
    RowSapiV1SimpleEarnFlexibleHistoryRateHistoryResponseDict,
)


class SapiV1SimpleEarnFlexibleHistoryRateHistoryResponse(SdkBaseModel):
    rows: list[RowSapiV1SimpleEarnFlexibleHistoryRateHistoryResponse]
    total: int


class SapiV1SimpleEarnFlexibleHistoryRateHistoryResponseDict(TypedDict):
    rows: list[RowSapiV1SimpleEarnFlexibleHistoryRateHistoryResponseDict]
    total: int
