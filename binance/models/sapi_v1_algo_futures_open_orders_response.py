from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .order_with_algo_id import OrderWithAlgoId, OrderWithAlgoIdDict


class SapiV1AlgoFuturesOpenOrdersResponse(SdkBaseModel):
    total: int
    orders: Optional[list[OrderWithAlgoId]] = UNSET


class SapiV1AlgoFuturesOpenOrdersResponseDict(TypedDict):
    total: int
    orders: NotRequired[list[OrderWithAlgoIdDict]]
