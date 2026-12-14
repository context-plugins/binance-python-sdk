from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .account_profit import AccountProfit, AccountProfitDict


class DataSapiV1MiningPaymentListResponse(SdkBaseModel):
    account_profits: list[AccountProfit] = Field(alias="accountProfits")
    total_num: int = Field(alias="totalNum")
    """Total Rows"""

    page_size: int = Field(alias="pageSize")
    """Rows per page"""


class DataSapiV1MiningPaymentListResponseDict(TypedDict):
    account_profits: list[AccountProfitDict]
    total_num: int
    page_size: int
