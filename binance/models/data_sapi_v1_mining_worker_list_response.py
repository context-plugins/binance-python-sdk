from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .worker_data import WorkerData, WorkerDataDict


class DataSapiV1MiningWorkerListResponse(SdkBaseModel):
    worker_datas: list[WorkerData] = Field(alias="workerDatas")
    total_num: int = Field(alias="totalNum")
    page_size: int = Field(alias="pageSize")


class DataSapiV1MiningWorkerListResponseDict(TypedDict):
    worker_datas: list[WorkerDataDict]
    total_num: int
    page_size: int
