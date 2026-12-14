from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_mining_pub_coin_list_response import (
    DataSapiV1MiningPubCoinListResponse,
    DataSapiV1MiningPubCoinListResponseDict,
)


class SapiV1MiningPubCoinListResponse(SdkBaseModel):
    code: int
    msg: str
    data: list[DataSapiV1MiningPubCoinListResponse]


class SapiV1MiningPubCoinListResponseDict(TypedDict):
    code: int
    msg: str
    data: list[DataSapiV1MiningPubCoinListResponseDict]
