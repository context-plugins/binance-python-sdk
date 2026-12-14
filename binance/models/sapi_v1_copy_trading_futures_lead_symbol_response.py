from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_copy_trading_futures_lead_symbol_response import (
    DataSapiV1CopyTradingFuturesLeadSymbolResponse,
    DataSapiV1CopyTradingFuturesLeadSymbolResponseDict,
)


class SapiV1CopyTradingFuturesLeadSymbolResponse(SdkBaseModel):
    code: str
    message: str
    data: DataSapiV1CopyTradingFuturesLeadSymbolResponse


class SapiV1CopyTradingFuturesLeadSymbolResponseDict(TypedDict):
    code: str
    message: str
    data: DataSapiV1CopyTradingFuturesLeadSymbolResponseDict
