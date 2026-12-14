from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .detail_row import DetailRow, DetailRowDict
from .quota import Quota, QuotaDict


class RowSapiV1SimpleEarnLockedListResponse(SdkBaseModel):
    project_id: str = Field(alias="projectId")
    detail: DetailRow
    quota: Quota


class RowSapiV1SimpleEarnLockedListResponseDict(TypedDict):
    project_id: str
    detail: DetailRowDict
    quota: QuotaDict
