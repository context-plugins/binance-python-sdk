from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_eth_staking_eth_history_redemption_history_response import (
    RowSapiV1EthStakingEthHistoryRedemptionHistoryResponse,
    RowSapiV1EthStakingEthHistoryRedemptionHistoryResponseDict,
)


class SapiV1EthStakingEthHistoryRedemptionHistoryResponse(SdkBaseModel):
    rows: list[RowSapiV1EthStakingEthHistoryRedemptionHistoryResponse]
    total: int


class SapiV1EthStakingEthHistoryRedemptionHistoryResponseDict(TypedDict):
    rows: list[RowSapiV1EthStakingEthHistoryRedemptionHistoryResponseDict]
    total: int
