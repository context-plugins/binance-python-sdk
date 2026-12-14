from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_mining_worker_detail_response import (
    DataSapiV1MiningWorkerDetailResponse,
    DataSapiV1MiningWorkerDetailResponseDict,
)


class SapiV1MiningWorkerDetailResponse(SdkBaseModel):
    code: int
    msg: str
    data: list[DataSapiV1MiningWorkerDetailResponse]


class SapiV1MiningWorkerDetailResponseDict(TypedDict):
    code: int
    msg: str
    data: list[DataSapiV1MiningWorkerDetailResponseDict]
