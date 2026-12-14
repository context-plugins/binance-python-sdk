from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_with_reference_no import DataWithReferenceNo, DataWithReferenceNoDict


class SapiV1GiftcardCreateCodeResponse(SdkBaseModel):
    code: str
    message: str
    data: DataWithReferenceNo
    success: bool


class SapiV1GiftcardCreateCodeResponseDict(TypedDict):
    code: str
    message: str
    data: DataWithReferenceNoDict
    success: bool
