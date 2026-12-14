from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..day_ticker import DayTicker, DayTickerDict

ApiV3TickerTradingDayResponse: TypeAlias = Annotated[
    DayTicker | list[DayTicker] | Unknown, Field(union_mode="left_to_right")
]

ApiV3TickerTradingDayResponseDict: TypeAlias = DayTickerDict | list[DayTickerDict]
