from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RowSapiV1AssetCustodyTransferHistoryResponse(SdkBaseModel):
    client_tran_id: str = Field(alias="clientTranId")
    transfer_type: str = Field(alias="transferType")
    asset: str
    amount: str
    time: int


class RowSapiV1AssetCustodyTransferHistoryResponseDict(TypedDict):
    client_tran_id: str
    transfer_type: str
    asset: str
    amount: str
    time: int
