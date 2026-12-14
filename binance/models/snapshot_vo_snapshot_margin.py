from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_snapshot_vo import DataSnapshotVo, DataSnapshotVoDict


class SnapshotVoSnapshotMargin(SdkBaseModel):
    data: DataSnapshotVo
    type_: str = Field(alias="type")
    update_time: int = Field(alias="updateTime")


class SnapshotVoSnapshotMarginDict(TypedDict):
    data: DataSnapshotVoDict
    type_: str
    update_time: int
