from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_eth_staking_eth_history_rewards_history_response import (
    RowSapiV1EthStakingEthHistoryRewardsHistoryResponse,
    RowSapiV1EthStakingEthHistoryRewardsHistoryResponseDict,
)


class SapiV1EthStakingEthHistoryRewardsHistoryResponse(SdkBaseModel):
    rows: list[RowSapiV1EthStakingEthHistoryRewardsHistoryResponse]
    total: int


class SapiV1EthStakingEthHistoryRewardsHistoryResponseDict(TypedDict):
    rows: list[RowSapiV1EthStakingEthHistoryRewardsHistoryResponseDict]
    total: int
