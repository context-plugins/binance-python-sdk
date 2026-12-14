from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_c2_c_order_match_list_user_order_history_response import (
    DataSapiV1C2COrderMatchListUserOrderHistoryResponse,
    DataSapiV1C2COrderMatchListUserOrderHistoryResponseDict,
)


class SapiV1C2COrderMatchListUserOrderHistoryResponse(SdkBaseModel):
    code: str
    message: str
    data: list[DataSapiV1C2COrderMatchListUserOrderHistoryResponse]
    total: int
    success: bool


class SapiV1C2COrderMatchListUserOrderHistoryResponseDict(TypedDict):
    code: str
    message: str
    data: list[DataSapiV1C2COrderMatchListUserOrderHistoryResponseDict]
    total: int
    success: bool
