from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_giftcard_buy_code_token_limit_response import (
    DataSapiV1GiftcardBuyCodeTokenLimitResponse,
    DataSapiV1GiftcardBuyCodeTokenLimitResponseDict,
)


class SapiV1GiftcardBuyCodeTokenLimitResponse(SdkBaseModel):
    code: str
    message: str
    data: DataSapiV1GiftcardBuyCodeTokenLimitResponse
    success: bool


class SapiV1GiftcardBuyCodeTokenLimitResponseDict(TypedDict):
    code: str
    message: str
    data: DataSapiV1GiftcardBuyCodeTokenLimitResponseDict
    success: bool
