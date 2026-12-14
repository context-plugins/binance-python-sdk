from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .list_sapi_v1_nft_history_withdraw_response import (
    ListSapiV1NftHistoryWithdrawResponse,
    ListSapiV1NftHistoryWithdrawResponseDict,
)


class SapiV1NftHistoryWithdrawResponse(SdkBaseModel):
    total: int
    list_: list[ListSapiV1NftHistoryWithdrawResponse] = Field(alias="list")


class SapiV1NftHistoryWithdrawResponseDict(TypedDict):
    total: int
    list_: list[ListSapiV1NftHistoryWithdrawResponseDict]
