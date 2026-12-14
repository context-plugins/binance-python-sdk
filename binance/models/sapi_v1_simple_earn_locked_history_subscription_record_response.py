from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_simple_earn_locked_history_subscription_record_response import (
    RowSapiV1SimpleEarnLockedHistorySubscriptionRecordResponse,
    RowSapiV1SimpleEarnLockedHistorySubscriptionRecordResponseDict,
)


class SapiV1SimpleEarnLockedHistorySubscriptionRecordResponse(SdkBaseModel):
    rows: list[RowSapiV1SimpleEarnLockedHistorySubscriptionRecordResponse]
    total: int


class SapiV1SimpleEarnLockedHistorySubscriptionRecordResponseDict(TypedDict):
    rows: list[RowSapiV1SimpleEarnLockedHistorySubscriptionRecordResponseDict]
    total: int
