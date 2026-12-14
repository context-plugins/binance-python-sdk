from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..margin_order_response_ack import MarginOrderResponseAck, MarginOrderResponseAckDict
from ..margin_order_response_full import MarginOrderResponseFull, MarginOrderResponseFullDict
from ..margin_order_response_result import MarginOrderResponseResult, MarginOrderResponseResultDict

SapiV1MarginOrderResponse: TypeAlias = Annotated[
    MarginOrderResponseFull | MarginOrderResponseResult | MarginOrderResponseAck | Unknown,
    Field(union_mode="left_to_right"),
]

SapiV1MarginOrderResponseDict: TypeAlias = (
    MarginOrderResponseFullDict | MarginOrderResponseResultDict | MarginOrderResponseAckDict
)
