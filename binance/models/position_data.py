from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PositionData(SdkBaseModel):
    symbol: str
    entry_price: float = Field(alias="entryPrice")
    mark_price: float = Field(alias="markPrice")
    position_amt: float = Field(alias="positionAmt")


class PositionDataDict(TypedDict):
    symbol: str
    entry_price: float
    mark_price: float
    position_amt: float
