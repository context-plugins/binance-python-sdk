from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BalanceSapiV3SubAccountAssetsResponse(SdkBaseModel):
    asset: str
    free: int
    locked: int


class BalanceSapiV3SubAccountAssetsResponseDict(TypedDict):
    asset: str
    free: int
    locked: int
