from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_copy_trading_futures_user_status_response import (
    DataSapiV1CopyTradingFuturesUserStatusResponse,
    DataSapiV1CopyTradingFuturesUserStatusResponseDict,
)


class SapiV1CopyTradingFuturesUserStatusResponse(SdkBaseModel):
    code: str
    message: str
    data: DataSapiV1CopyTradingFuturesUserStatusResponse
    success: bool


class SapiV1CopyTradingFuturesUserStatusResponseDict(TypedDict):
    code: str
    message: str
    data: DataSapiV1CopyTradingFuturesUserStatusResponseDict
    success: bool
