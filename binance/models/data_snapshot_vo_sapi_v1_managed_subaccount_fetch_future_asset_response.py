from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .assets_data import AssetsData, AssetsDataDict
from .position_data import PositionData, PositionDataDict


class DataSnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponse(SdkBaseModel):
    assets: list[AssetsData]
    position: list[PositionData]


class DataSnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponseDict(TypedDict):
    assets: list[AssetsDataDict]
    position: list[PositionDataDict]
