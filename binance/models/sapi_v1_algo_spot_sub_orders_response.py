from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .sub_order_sapi_v1_algo_spot_sub_orders_response import (
    SubOrderSapiV1AlgoSpotSubOrdersResponse,
    SubOrderSapiV1AlgoSpotSubOrdersResponseDict,
)


class SapiV1AlgoSpotSubOrdersResponse(SdkBaseModel):
    total: int
    executed_qty: str = Field(alias="executedQty")
    executed_amt: str = Field(alias="executedAmt")
    sub_orders: list[SubOrderSapiV1AlgoSpotSubOrdersResponse] = Field(alias="subOrders")


class SapiV1AlgoSpotSubOrdersResponseDict(TypedDict):
    total: int
    executed_qty: str
    executed_amt: str
    sub_orders: list[SubOrderSapiV1AlgoSpotSubOrdersResponseDict]
