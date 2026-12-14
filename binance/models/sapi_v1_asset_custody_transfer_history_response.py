from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_asset_custody_transfer_history_response import (
    RowSapiV1AssetCustodyTransferHistoryResponse,
    RowSapiV1AssetCustodyTransferHistoryResponseDict,
)


class SapiV1AssetCustodyTransferHistoryResponse(SdkBaseModel):
    total: int
    rows: list[RowSapiV1AssetCustodyTransferHistoryResponse]


class SapiV1AssetCustodyTransferHistoryResponseDict(TypedDict):
    total: int
    rows: list[RowSapiV1AssetCustodyTransferHistoryResponseDict]
