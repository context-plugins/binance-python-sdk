from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_simple_earn_locked_position_response import (
    RowSapiV1SimpleEarnLockedPositionResponse,
    RowSapiV1SimpleEarnLockedPositionResponseDict,
)


class SapiV1SimpleEarnLockedPositionResponse(SdkBaseModel):
    rows: list[RowSapiV1SimpleEarnLockedPositionResponse]
    total: int


class SapiV1SimpleEarnLockedPositionResponseDict(TypedDict):
    rows: list[RowSapiV1SimpleEarnLockedPositionResponseDict]
    total: int
