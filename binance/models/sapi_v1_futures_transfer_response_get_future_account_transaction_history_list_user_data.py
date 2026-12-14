from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_futures_transfer_response import (
    RowSapiV1FuturesTransferResponse,
    RowSapiV1FuturesTransferResponseDict,
)


class SapiV1FuturesTransferResponseGetFutureAccountTransactionHistoryListUserData(SdkBaseModel):
    rows: list[RowSapiV1FuturesTransferResponse]
    total: int


class SapiV1FuturesTransferResponseGetFutureAccountTransactionHistoryListUserDataDict(TypedDict):
    rows: list[RowSapiV1FuturesTransferResponseDict]
    total: int
