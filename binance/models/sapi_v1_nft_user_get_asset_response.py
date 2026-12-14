from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .list_sapi_v1_nft_user_get_asset_response import (
    ListSapiV1NftUserGetAssetResponse,
    ListSapiV1NftUserGetAssetResponseDict,
)


class SapiV1NftUserGetAssetResponse(SdkBaseModel):
    total: int
    list_: list[ListSapiV1NftUserGetAssetResponse] = Field(alias="list")


class SapiV1NftUserGetAssetResponseDict(TypedDict):
    total: int
    list_: list[ListSapiV1NftUserGetAssetResponseDict]
