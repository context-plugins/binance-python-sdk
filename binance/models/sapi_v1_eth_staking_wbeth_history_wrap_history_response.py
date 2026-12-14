from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_with_time import RowWithTime, RowWithTimeDict


class SapiV1EthStakingWbethHistoryWrapHistoryResponse(SdkBaseModel):
    rows: list[RowWithTime]
    total: int


class SapiV1EthStakingWbethHistoryWrapHistoryResponseDict(TypedDict):
    rows: list[RowWithTimeDict]
    total: int
