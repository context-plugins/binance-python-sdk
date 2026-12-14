from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_eth_staking_eth_history_rate_history_response import (
    RowSapiV1EthStakingEthHistoryRateHistoryResponse,
    RowSapiV1EthStakingEthHistoryRateHistoryResponseDict,
)


class SapiV1EthStakingEthHistoryRateHistoryResponse(SdkBaseModel):
    rows: list[RowSapiV1EthStakingEthHistoryRateHistoryResponse]
    total: int


class SapiV1EthStakingEthHistoryRateHistoryResponseDict(TypedDict):
    rows: list[RowSapiV1EthStakingEthHistoryRateHistoryResponseDict]
    total: int
