from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_mining_worker_list_response import (
    DataSapiV1MiningWorkerListResponse,
    DataSapiV1MiningWorkerListResponseDict,
)


class SapiV1MiningWorkerListResponse(SdkBaseModel):
    code: int
    msg: str
    data: DataSapiV1MiningWorkerListResponse


class SapiV1MiningWorkerListResponseDict(TypedDict):
    code: int
    msg: str
    data: DataSapiV1MiningWorkerListResponseDict
