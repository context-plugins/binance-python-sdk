from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_mining_payment_list_response import (
    DataSapiV1MiningPaymentListResponse,
    DataSapiV1MiningPaymentListResponseDict,
)


class SapiV1MiningPaymentListResponse(SdkBaseModel):
    code: int
    msg: str
    data: DataSapiV1MiningPaymentListResponse


class SapiV1MiningPaymentListResponseDict(TypedDict):
    code: int
    msg: str
    data: DataSapiV1MiningPaymentListResponseDict
