from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_pay_transactions_response import (
    DataSapiV1PayTransactionsResponse,
    DataSapiV1PayTransactionsResponseDict,
)


class SapiV1PayTransactionsResponse(SdkBaseModel):
    code: str
    message: str
    data: list[DataSapiV1PayTransactionsResponse]
    success: bool


class SapiV1PayTransactionsResponseDict(TypedDict):
    code: str
    message: str
    data: list[DataSapiV1PayTransactionsResponseDict]
    success: bool
