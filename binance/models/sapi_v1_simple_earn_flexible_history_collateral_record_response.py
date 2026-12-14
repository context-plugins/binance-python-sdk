from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_simple_earn_flexible_history_collateral_record_response import (
    RowSapiV1SimpleEarnFlexibleHistoryCollateralRecordResponse,
    RowSapiV1SimpleEarnFlexibleHistoryCollateralRecordResponseDict,
)


class SapiV1SimpleEarnFlexibleHistoryCollateralRecordResponse(SdkBaseModel):
    rows: list[RowSapiV1SimpleEarnFlexibleHistoryCollateralRecordResponse]
    total: int


class SapiV1SimpleEarnFlexibleHistoryCollateralRecordResponseDict(TypedDict):
    rows: list[RowSapiV1SimpleEarnFlexibleHistoryCollateralRecordResponseDict]
    total: int
