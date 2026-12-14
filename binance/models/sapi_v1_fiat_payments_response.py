from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_fiat_payments_response import DataSapiV1FiatPaymentsResponse, DataSapiV1FiatPaymentsResponseDict


class SapiV1FiatPaymentsResponse(SdkBaseModel):
    code: str
    message: str
    data: list[DataSapiV1FiatPaymentsResponse]
    total: int
    success: bool


class SapiV1FiatPaymentsResponseDict(TypedDict):
    code: str
    message: str
    data: list[DataSapiV1FiatPaymentsResponseDict]
    total: int
    success: bool
