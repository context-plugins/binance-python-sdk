from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .account_profit_data import AccountProfitData, AccountProfitDataDict


class DataSapiV1MiningPaymentUidResponse(SdkBaseModel):
    account_profits: list[AccountProfitData] = Field(alias="accountProfits")
    total_num: int = Field(alias="totalNum")
    page_size: int = Field(alias="pageSize")


class DataSapiV1MiningPaymentUidResponseDict(TypedDict):
    account_profits: list[AccountProfitDataDict]
    total_num: int
    page_size: int
