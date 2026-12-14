from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DataSapiV1CopyTradingFuturesUserStatusResponse(SdkBaseModel):
    is_lead_trader: bool = Field(alias="isLeadTrader")
    time: int


class DataSapiV1CopyTradingFuturesUserStatusResponseDict(TypedDict):
    is_lead_trader: bool
    time: int
