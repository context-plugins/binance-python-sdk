from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .asset_with_asset import AssetWithAsset, AssetWithAssetDict


class SubAccountCoinFuturesDetails(SdkBaseModel):
    email: str
    assets: list[AssetWithAsset]
    can_deposit: bool = Field(alias="canDeposit")
    can_trade: bool = Field(alias="canTrade")
    can_withdraw: bool = Field(alias="canWithdraw")
    fee_tier: int = Field(alias="feeTier")
    update_time: int = Field(alias="updateTime")


class SubAccountCoinFuturesDetailsDict(TypedDict):
    email: str
    assets: list[AssetWithAssetDict]
    can_deposit: bool
    can_trade: bool
    can_withdraw: bool
    fee_tier: int
    update_time: int
