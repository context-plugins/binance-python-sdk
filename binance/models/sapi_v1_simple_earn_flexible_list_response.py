from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_simple_earn_flexible_list_response import (
    RowSapiV1SimpleEarnFlexibleListResponse,
    RowSapiV1SimpleEarnFlexibleListResponseDict,
)


class SapiV1SimpleEarnFlexibleListResponse(SdkBaseModel):
    rows: list[RowSapiV1SimpleEarnFlexibleListResponse]
    total: int


class SapiV1SimpleEarnFlexibleListResponseDict(TypedDict):
    rows: list[RowSapiV1SimpleEarnFlexibleListResponseDict]
    total: int
