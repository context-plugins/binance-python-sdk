from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_eth_staking_eth_history_staking_history_response import (
    RowSapiV1EthStakingEthHistoryStakingHistoryResponse,
    RowSapiV1EthStakingEthHistoryStakingHistoryResponseDict,
)


class SapiV1EthStakingEthHistoryStakingHistoryResponse(SdkBaseModel):
    rows: list[RowSapiV1EthStakingEthHistoryStakingHistoryResponse]
    total: int


class SapiV1EthStakingEthHistoryStakingHistoryResponseDict(TypedDict):
    rows: list[RowSapiV1EthStakingEthHistoryStakingHistoryResponseDict]
    total: int
