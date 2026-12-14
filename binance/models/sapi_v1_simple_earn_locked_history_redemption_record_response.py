from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_simple_earn_locked_history_redemption_record_response import (
    RowSapiV1SimpleEarnLockedHistoryRedemptionRecordResponse,
    RowSapiV1SimpleEarnLockedHistoryRedemptionRecordResponseDict,
)


class SapiV1SimpleEarnLockedHistoryRedemptionRecordResponse(SdkBaseModel):
    rows: list[RowSapiV1SimpleEarnLockedHistoryRedemptionRecordResponse]
    total: int


class SapiV1SimpleEarnLockedHistoryRedemptionRecordResponseDict(TypedDict):
    rows: list[RowSapiV1SimpleEarnLockedHistoryRedemptionRecordResponseDict]
    total: int
