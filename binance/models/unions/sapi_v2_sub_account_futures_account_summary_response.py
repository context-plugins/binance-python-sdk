from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..sub_account_coin_futures_summary import SubAccountCoinFuturesSummary, SubAccountCoinFuturesSummaryDict
from ..sub_account_usdt_futures_summary import SubAccountUsdtFuturesSummary, SubAccountUsdtFuturesSummaryDict

SapiV2SubAccountFuturesAccountSummaryResponse: TypeAlias = Annotated[
    SubAccountUsdtFuturesSummary | SubAccountCoinFuturesSummary | Unknown, Field(union_mode="left_to_right")
]

SapiV2SubAccountFuturesAccountSummaryResponseDict: TypeAlias = (
    SubAccountUsdtFuturesSummaryDict | SubAccountCoinFuturesSummaryDict
)
