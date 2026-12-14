from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SapiV1SubAccountFuturesInternalTransferResponseVariantVfyznh(SdkBaseModel):
    success: bool
    txn_id: str = Field(alias="txnId")


class SapiV1SubAccountFuturesInternalTransferResponseVariantVfyznhDict(TypedDict):
    success: bool
    txn_id: str
