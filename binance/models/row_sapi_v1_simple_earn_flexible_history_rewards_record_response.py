from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RowSapiV1SimpleEarnFlexibleHistoryRewardsRecordResponse(SdkBaseModel):
    asset: str
    rewards: str
    project_id: str = Field(alias="projectId")
    type_: str = Field(alias="type")
    time: int


class RowSapiV1SimpleEarnFlexibleHistoryRewardsRecordResponseDict(TypedDict):
    asset: str
    rewards: str
    project_id: str
    type_: str
    time: int
