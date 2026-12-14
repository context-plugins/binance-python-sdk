from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_account_api_trading_status_response import (
    DataSapiV1AccountApiTradingStatusResponse,
    DataSapiV1AccountApiTradingStatusResponseDict,
)


class SapiV1AccountApiTradingStatusResponse(SdkBaseModel):
    data: DataSapiV1AccountApiTradingStatusResponse


class SapiV1AccountApiTradingStatusResponseDict(TypedDict):
    data: DataSapiV1AccountApiTradingStatusResponseDict
