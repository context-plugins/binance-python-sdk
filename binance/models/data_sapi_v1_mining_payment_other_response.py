from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .other_profit import OtherProfit, OtherProfitDict


class DataSapiV1MiningPaymentOtherResponse(SdkBaseModel):
    other_profits: list[OtherProfit] = Field(alias="otherProfits")
    total_num: int = Field(alias="totalNum")
    """Total Rows"""

    page_size: int = Field(alias="pageSize")
    """Rows per page"""


class DataSapiV1MiningPaymentOtherResponseDict(TypedDict):
    other_profits: list[OtherProfitDict]
    total_num: int
    page_size: int
