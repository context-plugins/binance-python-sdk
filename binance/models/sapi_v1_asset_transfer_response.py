from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_asset_transfer_response import RowSapiV1AssetTransferResponse, RowSapiV1AssetTransferResponseDict


class SapiV1AssetTransferResponse(SdkBaseModel):
    total: int
    rows: list[RowSapiV1AssetTransferResponse]


class SapiV1AssetTransferResponseDict(TypedDict):
    total: int
    rows: list[RowSapiV1AssetTransferResponseDict]
