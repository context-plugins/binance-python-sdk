from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_mining_statistics_user_list_response import (
    DataSapiV1MiningStatisticsUserListResponse,
    DataSapiV1MiningStatisticsUserListResponseDict,
)


class SapiV1MiningStatisticsUserListResponse(SdkBaseModel):
    code: int
    msg: str
    data: list[DataSapiV1MiningStatisticsUserListResponse]


class SapiV1MiningStatisticsUserListResponseDict(TypedDict):
    code: int
    msg: str
    data: list[DataSapiV1MiningStatisticsUserListResponseDict]
