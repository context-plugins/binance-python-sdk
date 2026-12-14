from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_eth_staking_eth_history_wbeth_rewards_history_response import (
    RowSapiV1EthStakingEthHistoryWbethRewardsHistoryResponse,
    RowSapiV1EthStakingEthHistoryWbethRewardsHistoryResponseDict,
)


class SapiV1EthStakingEthHistoryWbethRewardsHistoryResponse(SdkBaseModel):
    est_rewards_in_eth: str = Field(alias="estRewardsInETH")
    rows: list[RowSapiV1EthStakingEthHistoryWbethRewardsHistoryResponse]
    total: int


class SapiV1EthStakingEthHistoryWbethRewardsHistoryResponseDict(TypedDict):
    est_rewards_in_eth: str
    rows: list[RowSapiV1EthStakingEthHistoryWbethRewardsHistoryResponseDict]
    total: int
