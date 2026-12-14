from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..canceled_margin_order_detail import CanceledMarginOrderDetail, CanceledMarginOrderDetailDict
from ..margin_oco_order import MarginOcoOrder, MarginOcoOrderDict

SapiV1MarginOpenOrdersResponse: TypeAlias = Annotated[
    CanceledMarginOrderDetail | MarginOcoOrder | Unknown, Field(union_mode="left_to_right")
]

SapiV1MarginOpenOrdersResponseDict: TypeAlias = CanceledMarginOrderDetailDict | MarginOcoOrderDict
