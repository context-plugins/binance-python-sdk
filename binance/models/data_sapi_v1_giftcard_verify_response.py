from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DataSapiV1GiftcardVerifyResponse(SdkBaseModel):
    valid: bool
    token: str
    amount: str


class DataSapiV1GiftcardVerifyResponseDict(TypedDict):
    valid: bool
    token: str
    amount: str
