from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .list_sapi_v1_convert_trade_flow_response import (
    ListSapiV1ConvertTradeFlowResponse,
    ListSapiV1ConvertTradeFlowResponseDict,
)


class SapiV1ConvertTradeFlowResponse(SdkBaseModel):
    list_: list[ListSapiV1ConvertTradeFlowResponse] = Field(alias="list")
    start_time: int = Field(alias="startTime")
    end_time: int = Field(alias="endTime")
    limit: int
    more_data: bool = Field(alias="moreData")


class SapiV1ConvertTradeFlowResponseDict(TypedDict):
    list_: list[ListSapiV1ConvertTradeFlowResponseDict]
    start_time: int
    end_time: int
    limit: int
    more_data: bool
