from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_simple_earn_locked_list_response import (
    RowSapiV1SimpleEarnLockedListResponse,
    RowSapiV1SimpleEarnLockedListResponseDict,
)


class SapiV1SimpleEarnLockedListResponse(SdkBaseModel):
    rows: list[RowSapiV1SimpleEarnLockedListResponse]
    total: int


class SapiV1SimpleEarnLockedListResponseDict(TypedDict):
    rows: list[RowSapiV1SimpleEarnLockedListResponseDict]
    total: int
