from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_mining_payment_other_response import (
    DataSapiV1MiningPaymentOtherResponse,
    DataSapiV1MiningPaymentOtherResponseDict,
)


class SapiV1MiningPaymentOtherResponse(SdkBaseModel):
    code: int
    msg: str
    data: DataSapiV1MiningPaymentOtherResponse


class SapiV1MiningPaymentOtherResponseDict(TypedDict):
    code: int
    msg: str
    data: DataSapiV1MiningPaymentOtherResponseDict
