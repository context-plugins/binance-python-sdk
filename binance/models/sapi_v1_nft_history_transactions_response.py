from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .list_sapi_v1_nft_history_transactions_response import (
    ListSapiV1NftHistoryTransactionsResponse,
    ListSapiV1NftHistoryTransactionsResponseDict,
)


class SapiV1NftHistoryTransactionsResponse(SdkBaseModel):
    total: int
    list_: list[ListSapiV1NftHistoryTransactionsResponse] = Field(alias="list")


class SapiV1NftHistoryTransactionsResponseDict(TypedDict):
    total: int
    list_: list[ListSapiV1NftHistoryTransactionsResponseDict]
