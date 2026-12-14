from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .asset_data import AssetData, AssetDataDict
from .position import Position, PositionDict


class DataSnapshotVoSnapshotFutures(SdkBaseModel):
    assets: list[AssetData]
    position: list[Position]


class DataSnapshotVoSnapshotFuturesDict(TypedDict):
    assets: list[AssetDataDict]
    position: list[PositionDict]
