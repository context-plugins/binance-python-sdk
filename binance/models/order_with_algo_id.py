from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OrderWithAlgoId(SdkBaseModel):
    algo_id: int = Field(alias="algoId")
    symbol: str
    side: str
    position_side: str = Field(alias="positionSide")
    total_qty: str = Field(alias="totalQty")
    executed_qty: str = Field(alias="executedQty")
    executed_amt: str = Field(alias="executedAmt")
    avg_price: str = Field(alias="avgPrice")
    client_algo_id: str = Field(alias="clientAlgoId")
    book_time: int = Field(alias="bookTime")
    end_time: int = Field(alias="endTime")
    algo_status: str = Field(alias="algoStatus")
    algo_type: str = Field(alias="algoType")
    urgency: str


class OrderWithAlgoIdDict(TypedDict):
    algo_id: int
    symbol: str
    side: str
    position_side: str
    total_qty: str
    executed_qty: str
    executed_amt: str
    avg_price: str
    client_algo_id: str
    book_time: int
    end_time: int
    algo_status: str
    algo_type: str
    urgency: str
