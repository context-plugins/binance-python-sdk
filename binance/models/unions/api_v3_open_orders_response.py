from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..oco_order import OcoOrder, OcoOrderDict
from ..order import Order, OrderDict

ApiV3OpenOrdersResponse: TypeAlias = Annotated[Order | OcoOrder | Unknown, Field(union_mode="left_to_right")]

ApiV3OpenOrdersResponseDict: TypeAlias = OrderDict | OcoOrderDict
