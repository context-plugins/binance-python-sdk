from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .list_sapi_v1_nft_history_deposit_response import (
    ListSapiV1NftHistoryDepositResponse,
    ListSapiV1NftHistoryDepositResponseDict,
)


class SapiV1NftHistoryDepositResponse(SdkBaseModel):
    total: int
    list_: list[ListSapiV1NftHistoryDepositResponse] = Field(alias="list")


class SapiV1NftHistoryDepositResponseDict(TypedDict):
    total: int
    list_: list[ListSapiV1NftHistoryDepositResponseDict]
