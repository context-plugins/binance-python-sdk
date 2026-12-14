from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_simple_earn_flexible_history_rewards_record_response import (
    RowSapiV1SimpleEarnFlexibleHistoryRewardsRecordResponse,
    RowSapiV1SimpleEarnFlexibleHistoryRewardsRecordResponseDict,
)


class SapiV1SimpleEarnFlexibleHistoryRewardsRecordResponse(SdkBaseModel):
    rows: list[RowSapiV1SimpleEarnFlexibleHistoryRewardsRecordResponse]
    total: int


class SapiV1SimpleEarnFlexibleHistoryRewardsRecordResponseDict(TypedDict):
    rows: list[RowSapiV1SimpleEarnFlexibleHistoryRewardsRecordResponseDict]
    total: int
