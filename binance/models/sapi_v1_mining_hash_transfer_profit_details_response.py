from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_mining_hash_transfer_profit_details_response import (
    DataSapiV1MiningHashTransferProfitDetailsResponse,
    DataSapiV1MiningHashTransferProfitDetailsResponseDict,
)


class SapiV1MiningHashTransferProfitDetailsResponse(SdkBaseModel):
    code: int
    msg: str
    data: DataSapiV1MiningHashTransferProfitDetailsResponse


class SapiV1MiningHashTransferProfitDetailsResponseDict(TypedDict):
    code: int
    msg: str
    data: DataSapiV1MiningHashTransferProfitDetailsResponseDict
