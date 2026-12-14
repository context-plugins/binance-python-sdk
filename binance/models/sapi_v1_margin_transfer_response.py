from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_margin_transfer_response import RowSapiV1MarginTransferResponse, RowSapiV1MarginTransferResponseDict


class SapiV1MarginTransferResponse(SdkBaseModel):
    rows: list[RowSapiV1MarginTransferResponse]
    total: int


class SapiV1MarginTransferResponseDict(TypedDict):
    rows: list[RowSapiV1MarginTransferResponseDict]
    total: int
