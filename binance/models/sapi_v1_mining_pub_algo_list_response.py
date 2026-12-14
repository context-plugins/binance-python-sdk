from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_mining_pub_algo_list_response import (
    DataSapiV1MiningPubAlgoListResponse,
    DataSapiV1MiningPubAlgoListResponseDict,
)


class SapiV1MiningPubAlgoListResponse(SdkBaseModel):
    code: int
    msg: str
    data: list[DataSapiV1MiningPubAlgoListResponse]


class SapiV1MiningPubAlgoListResponseDict(TypedDict):
    code: int
    msg: str
    data: list[DataSapiV1MiningPubAlgoListResponseDict]
