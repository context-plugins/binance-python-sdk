from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListSapiV1NftUserGetAssetResponse(SdkBaseModel):
    network: str
    contract_address: str = Field(alias="contractAddress")
    token_id: str = Field(alias="tokenId")


class ListSapiV1NftUserGetAssetResponseDict(TypedDict):
    network: str
    contract_address: str
    token_id: str
