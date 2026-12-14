from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..book_ticker import BookTicker, BookTickerDict

ApiV3TickerBookTickerResponse: TypeAlias = Annotated[
    BookTicker | list[BookTicker] | Unknown, Field(union_mode="left_to_right")
]

ApiV3TickerBookTickerResponseDict: TypeAlias = BookTickerDict | list[BookTickerDict]
