from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_mining_hash_transfer_config_details_list_response import (
    DataSapiV1MiningHashTransferConfigDetailsListResponse,
    DataSapiV1MiningHashTransferConfigDetailsListResponseDict,
)


class SapiV1MiningHashTransferConfigDetailsListResponse(SdkBaseModel):
    code: int
    msg: str
    data: DataSapiV1MiningHashTransferConfigDetailsListResponse


class SapiV1MiningHashTransferConfigDetailsListResponseDict(TypedDict):
    code: int
    msg: str
    data: DataSapiV1MiningHashTransferConfigDetailsListResponseDict
