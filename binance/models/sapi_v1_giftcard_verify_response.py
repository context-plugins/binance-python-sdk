from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_giftcard_verify_response import (
    DataSapiV1GiftcardVerifyResponse,
    DataSapiV1GiftcardVerifyResponseDict,
)


class SapiV1GiftcardVerifyResponse(SdkBaseModel):
    code: str
    message: str
    data: DataSapiV1GiftcardVerifyResponse
    success: bool


class SapiV1GiftcardVerifyResponseDict(TypedDict):
    code: str
    message: str
    data: DataSapiV1GiftcardVerifyResponseDict
    success: bool
