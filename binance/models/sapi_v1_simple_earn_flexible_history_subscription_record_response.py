from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_simple_earn_flexible_history_subscription_record_response import (
    RowSapiV1SimpleEarnFlexibleHistorySubscriptionRecordResponse,
    RowSapiV1SimpleEarnFlexibleHistorySubscriptionRecordResponseDict,
)


class SapiV1SimpleEarnFlexibleHistorySubscriptionRecordResponse(SdkBaseModel):
    rows: list[RowSapiV1SimpleEarnFlexibleHistorySubscriptionRecordResponse]
    total: int


class SapiV1SimpleEarnFlexibleHistorySubscriptionRecordResponseDict(TypedDict):
    rows: list[RowSapiV1SimpleEarnFlexibleHistorySubscriptionRecordResponseDict]
    total: int
