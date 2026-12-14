from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_asset_convert_transfer_query_by_page_response import (
    RowSapiV1AssetConvertTransferQueryByPageResponse,
    RowSapiV1AssetConvertTransferQueryByPageResponseDict,
)


class SapiV1AssetConvertTransferQueryByPageResponse(SdkBaseModel):
    total: int
    rows: list[RowSapiV1AssetConvertTransferQueryByPageResponse]


class SapiV1AssetConvertTransferQueryByPageResponseDict(TypedDict):
    total: int
    rows: list[RowSapiV1AssetConvertTransferQueryByPageResponseDict]
