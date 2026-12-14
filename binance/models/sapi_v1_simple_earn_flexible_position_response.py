from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_simple_earn_flexible_position_response import (
    RowSapiV1SimpleEarnFlexiblePositionResponse,
    RowSapiV1SimpleEarnFlexiblePositionResponseDict,
)


class SapiV1SimpleEarnFlexiblePositionResponse(SdkBaseModel):
    rows: list[RowSapiV1SimpleEarnFlexiblePositionResponse]
    total: int


class SapiV1SimpleEarnFlexiblePositionResponseDict(TypedDict):
    rows: list[RowSapiV1SimpleEarnFlexiblePositionResponseDict]
    total: int
