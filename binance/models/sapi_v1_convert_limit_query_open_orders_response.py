from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .list_sapi_v1_convert_limit_query_open_orders_response import (
    ListSapiV1ConvertLimitQueryOpenOrdersResponse,
    ListSapiV1ConvertLimitQueryOpenOrdersResponseDict,
)


class SapiV1ConvertLimitQueryOpenOrdersResponse(SdkBaseModel):
    list_: list[ListSapiV1ConvertLimitQueryOpenOrdersResponse] = Field(alias="list")


class SapiV1ConvertLimitQueryOpenOrdersResponseDict(TypedDict):
    list_: list[ListSapiV1ConvertLimitQueryOpenOrdersResponseDict]
