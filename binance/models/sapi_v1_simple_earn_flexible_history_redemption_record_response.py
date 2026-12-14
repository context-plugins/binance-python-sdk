from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_simple_earn_flexible_history_redemption_record_response import (
    RowSapiV1SimpleEarnFlexibleHistoryRedemptionRecordResponse,
    RowSapiV1SimpleEarnFlexibleHistoryRedemptionRecordResponseDict,
)


class SapiV1SimpleEarnFlexibleHistoryRedemptionRecordResponse(SdkBaseModel):
    rows: list[RowSapiV1SimpleEarnFlexibleHistoryRedemptionRecordResponse]
    total: int


class SapiV1SimpleEarnFlexibleHistoryRedemptionRecordResponseDict(TypedDict):
    rows: list[RowSapiV1SimpleEarnFlexibleHistoryRedemptionRecordResponseDict]
    total: int
