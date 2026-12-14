from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_snapshot_vo_sapi_v1_managed_subaccount_fetch_future_asset_response import (
    DataSnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponse,
    DataSnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponseDict,
)


class SnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponse(SdkBaseModel):
    type_: str = Field(alias="type")
    update_time: int = Field(alias="updateTime")
    data: DataSnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponse


class SnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponseDict(TypedDict):
    type_: str
    update_time: int
    data: DataSnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponseDict
