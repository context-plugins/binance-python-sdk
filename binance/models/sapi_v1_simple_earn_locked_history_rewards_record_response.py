from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_simple_earn_locked_history_rewards_record_response import (
    RowSapiV1SimpleEarnLockedHistoryRewardsRecordResponse,
    RowSapiV1SimpleEarnLockedHistoryRewardsRecordResponseDict,
)


class SapiV1SimpleEarnLockedHistoryRewardsRecordResponse(SdkBaseModel):
    rows: list[RowSapiV1SimpleEarnLockedHistoryRewardsRecordResponse]
    total: int


class SapiV1SimpleEarnLockedHistoryRewardsRecordResponseDict(TypedDict):
    rows: list[RowSapiV1SimpleEarnLockedHistoryRewardsRecordResponseDict]
    total: int
