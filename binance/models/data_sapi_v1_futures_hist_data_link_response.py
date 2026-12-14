from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DataSapiV1FuturesHistDataLinkResponse(SdkBaseModel):
    day: str
    url: str


class DataSapiV1FuturesHistDataLinkResponseDict(TypedDict):
    day: str
    url: str
