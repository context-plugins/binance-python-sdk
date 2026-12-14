from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .order_with_algo_id_without_position_side import (
    OrderWithAlgoIdWithoutPositionSide,
    OrderWithAlgoIdWithoutPositionSideDict,
)


class SapiV1AlgoSpotHistoricalOrdersResponse(SdkBaseModel):
    total: int
    orders: list[OrderWithAlgoIdWithoutPositionSide]


class SapiV1AlgoSpotHistoricalOrdersResponseDict(TypedDict):
    total: int
    orders: list[OrderWithAlgoIdWithoutPositionSideDict]
