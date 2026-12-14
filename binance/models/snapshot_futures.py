from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .snapshot_vo_snapshot_futures import SnapshotVoSnapshotFutures, SnapshotVoSnapshotFuturesDict


class SnapshotFutures(SdkBaseModel):
    code: int
    msg: str
    snapshot_vos: list[SnapshotVoSnapshotFutures] = Field(alias="snapshotVos")


class SnapshotFuturesDict(TypedDict):
    code: int
    msg: str
    snapshot_vos: list[SnapshotVoSnapshotFuturesDict]
