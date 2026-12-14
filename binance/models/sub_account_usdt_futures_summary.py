from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .future_account_summary_resp import FutureAccountSummaryResp, FutureAccountSummaryRespDict


class SubAccountUsdtFuturesSummary(SdkBaseModel):
    future_account_summary_resp: FutureAccountSummaryResp = Field(alias="futureAccountSummaryResp")


class SubAccountUsdtFuturesSummaryDict(TypedDict):
    future_account_summary_resp: FutureAccountSummaryRespDict
