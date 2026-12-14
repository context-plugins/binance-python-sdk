from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..ticker import Ticker, TickerDict

ApiV3Ticker24HrResponse: TypeAlias = Annotated[Ticker | list[Ticker] | Unknown, Field(union_mode="left_to_right")]

ApiV3Ticker24HrResponseDict: TypeAlias = TickerDict | list[TickerDict]
