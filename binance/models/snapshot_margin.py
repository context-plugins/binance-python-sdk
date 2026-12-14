from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .snapshot_vo_snapshot_margin import SnapshotVoSnapshotMargin, SnapshotVoSnapshotMarginDict


class SnapshotMargin(SdkBaseModel):
    code: int
    msg: str
    snapshot_vos: list[SnapshotVoSnapshotMargin] = Field(alias="snapshotVos")


class SnapshotMarginDict(TypedDict):
    code: int
    msg: str
    snapshot_vos: list[SnapshotVoSnapshotMarginDict]
