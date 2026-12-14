from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_asset_ledger_transfer_cloud_mining_query_by_page_response import (
    RowSapiV1AssetLedgerTransferCloudMiningQueryByPageResponse,
    RowSapiV1AssetLedgerTransferCloudMiningQueryByPageResponseDict,
)


class SapiV1AssetLedgerTransferCloudMiningQueryByPageResponse(SdkBaseModel):
    total: int
    rows: list[RowSapiV1AssetLedgerTransferCloudMiningQueryByPageResponse]


class SapiV1AssetLedgerTransferCloudMiningQueryByPageResponseDict(TypedDict):
    total: int
    rows: list[RowSapiV1AssetLedgerTransferCloudMiningQueryByPageResponseDict]
