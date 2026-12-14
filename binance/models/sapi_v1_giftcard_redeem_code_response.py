from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_giftcard_redeem_code_response import (
    DataSapiV1GiftcardRedeemCodeResponse,
    DataSapiV1GiftcardRedeemCodeResponseDict,
)


class SapiV1GiftcardRedeemCodeResponse(SdkBaseModel):
    code: str
    message: str
    data: DataSapiV1GiftcardRedeemCodeResponse
    success: bool


class SapiV1GiftcardRedeemCodeResponseDict(TypedDict):
    code: str
    message: str
    data: DataSapiV1GiftcardRedeemCodeResponseDict
    success: bool
