from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .order_with_algo_id import OrderWithAlgoId, OrderWithAlgoIdDict


class SapiV1AlgoFuturesHistoricalOrdersResponse(SdkBaseModel):
    total: int
    orders: list[OrderWithAlgoId]


class SapiV1AlgoFuturesHistoricalOrdersResponseDict(TypedDict):
    total: int
    orders: list[OrderWithAlgoIdDict]
