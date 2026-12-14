from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_fiat_orders_response import DataSapiV1FiatOrdersResponse, DataSapiV1FiatOrdersResponseDict


class SapiV1FiatOrdersResponse(SdkBaseModel):
    code: str
    message: str
    data: list[DataSapiV1FiatOrdersResponse]
    total: int
    success: bool


class SapiV1FiatOrdersResponseDict(TypedDict):
    code: str
    message: str
    data: list[DataSapiV1FiatOrdersResponseDict]
    total: int
    success: bool
