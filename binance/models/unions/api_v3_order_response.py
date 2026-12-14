from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..order_response_ack import OrderResponseAck, OrderResponseAckDict
from ..order_response_full import OrderResponseFull, OrderResponseFullDict
from ..order_response_result import OrderResponseResult, OrderResponseResultDict

ApiV3OrderResponse: TypeAlias = Annotated[
    OrderResponseFull | OrderResponseResult | OrderResponseAck | Unknown, Field(union_mode="left_to_right")
]

ApiV3OrderResponseDict: TypeAlias = OrderResponseFullDict | OrderResponseResultDict | OrderResponseAckDict
