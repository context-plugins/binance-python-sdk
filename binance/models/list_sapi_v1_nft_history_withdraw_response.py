from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListSapiV1NftHistoryWithdrawResponse(SdkBaseModel):
    network: str
    tx_id: str = Field(alias="txID")
    contract_adrress: str = Field(alias="contractAdrress")
    token_id: str = Field(alias="tokenId")
    timestamp: int
    fee: float
    fee_asset: str = Field(alias="feeAsset")


class ListSapiV1NftHistoryWithdrawResponseDict(TypedDict):
    network: str
    tx_id: str
    contract_adrress: str
    token_id: str
    timestamp: int
    fee: float
    fee_asset: str
