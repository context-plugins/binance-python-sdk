from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .future_account_resp import FutureAccountResp, FutureAccountRespDict


class SubAccountUsdtFuturesDetails(SdkBaseModel):
    future_account_resp: FutureAccountResp = Field(alias="futureAccountResp")


class SubAccountUsdtFuturesDetailsDict(TypedDict):
    future_account_resp: FutureAccountRespDict
