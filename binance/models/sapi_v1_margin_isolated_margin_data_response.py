from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_sapi_v1_margin_isolated_margin_data_response import (
    DataSapiV1MarginIsolatedMarginDataResponse,
    DataSapiV1MarginIsolatedMarginDataResponseDict,
)


class SapiV1MarginIsolatedMarginDataResponse(SdkBaseModel):
    vip_level: Optional[int] = Field(default=UNSET, alias="vipLevel")
    symbol: Optional[str] = UNSET
    leverage: Optional[str] = UNSET
    data: Optional[list[DataSapiV1MarginIsolatedMarginDataResponse]] = UNSET


class SapiV1MarginIsolatedMarginDataResponseDict(TypedDict):
    vip_level: NotRequired[int]
    symbol: NotRequired[str]
    leverage: NotRequired[str]
    data: NotRequired[list[DataSapiV1MarginIsolatedMarginDataResponseDict]]
