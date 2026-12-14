from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .order_with_algo_id_without_position_side import (
    OrderWithAlgoIdWithoutPositionSide,
    OrderWithAlgoIdWithoutPositionSideDict,
)


class SapiV1AlgoSpotOpenOrdersResponse(SdkBaseModel):
    total: int
    orders: list[OrderWithAlgoIdWithoutPositionSide]


class SapiV1AlgoSpotOpenOrdersResponseDict(TypedDict):
    total: int
    orders: list[OrderWithAlgoIdWithoutPositionSideDict]
