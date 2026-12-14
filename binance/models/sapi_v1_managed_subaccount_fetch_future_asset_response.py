from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .snapshot_vo_sapi_v1_managed_subaccount_fetch_future_asset_response import (
    SnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponse,
    SnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponseDict,
)


class SapiV1ManagedSubaccountFetchFutureAssetResponse(SdkBaseModel):
    code: int
    message: str
    snapshot_vos: list[SnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponse] = Field(alias="snapshotVos")


class SapiV1ManagedSubaccountFetchFutureAssetResponseDict(TypedDict):
    code: int
    message: str
    snapshot_vos: list[SnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponseDict]
