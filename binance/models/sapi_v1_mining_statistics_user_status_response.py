from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_mining_statistics_user_status_response import (
    DataSapiV1MiningStatisticsUserStatusResponse,
    DataSapiV1MiningStatisticsUserStatusResponseDict,
)


class SapiV1MiningStatisticsUserStatusResponse(SdkBaseModel):
    code: int
    msg: str
    data: DataSapiV1MiningStatisticsUserStatusResponse


class SapiV1MiningStatisticsUserStatusResponseDict(TypedDict):
    code: int
    msg: str
    data: DataSapiV1MiningStatisticsUserStatusResponseDict
