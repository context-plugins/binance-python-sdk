from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_mining_payment_uid_response import (
    DataSapiV1MiningPaymentUidResponse,
    DataSapiV1MiningPaymentUidResponseDict,
)


class SapiV1MiningPaymentUidResponse(SdkBaseModel):
    code: int
    msg: str
    data: DataSapiV1MiningPaymentUidResponse


class SapiV1MiningPaymentUidResponseDict(TypedDict):
    code: int
    msg: str
    data: DataSapiV1MiningPaymentUidResponseDict
