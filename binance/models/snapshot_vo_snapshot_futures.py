from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_snapshot_vo_snapshot_futures import DataSnapshotVoSnapshotFutures, DataSnapshotVoSnapshotFuturesDict


class SnapshotVoSnapshotFutures(SdkBaseModel):
    data: DataSnapshotVoSnapshotFutures
    type_: str = Field(alias="type")
    update_time: int = Field(alias="updateTime")


class SnapshotVoSnapshotFuturesDict(TypedDict):
    data: DataSnapshotVoSnapshotFuturesDict
    type_: str
    update_time: int
