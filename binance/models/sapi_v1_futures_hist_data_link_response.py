from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_futures_hist_data_link_response import (
    DataSapiV1FuturesHistDataLinkResponse,
    DataSapiV1FuturesHistDataLinkResponseDict,
)


class SapiV1FuturesHistDataLinkResponse(SdkBaseModel):
    data: list[DataSapiV1FuturesHistDataLinkResponse]


class SapiV1FuturesHistDataLinkResponseDict(TypedDict):
    data: list[DataSapiV1FuturesHistDataLinkResponseDict]
