from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_asset_asset_dividend_response import (
    RowSapiV1AssetAssetDividendResponse,
    RowSapiV1AssetAssetDividendResponseDict,
)


class SapiV1AssetAssetDividendResponse(SdkBaseModel):
    rows: list[RowSapiV1AssetAssetDividendResponse]
    total: int


class SapiV1AssetAssetDividendResponseDict(TypedDict):
    rows: list[RowSapiV1AssetAssetDividendResponseDict]
    total: int
