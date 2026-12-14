from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .balance_sapi_v3_sub_account_assets_response import (
    BalanceSapiV3SubAccountAssetsResponse,
    BalanceSapiV3SubAccountAssetsResponseDict,
)


class SapiV3SubAccountAssetsResponse(SdkBaseModel):
    balances: list[BalanceSapiV3SubAccountAssetsResponse]


class SapiV3SubAccountAssetsResponseDict(TypedDict):
    balances: list[BalanceSapiV3SubAccountAssetsResponseDict]
