from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..price_ticker import PriceTicker, PriceTickerDict

ApiV3TickerPriceResponse: TypeAlias = Annotated[
    PriceTicker | list[PriceTicker] | Unknown, Field(union_mode="left_to_right")
]

ApiV3TickerPriceResponseDict: TypeAlias = PriceTickerDict | list[PriceTickerDict]
