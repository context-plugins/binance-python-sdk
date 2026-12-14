from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..sub_account_coin_futures_details import SubAccountCoinFuturesDetails, SubAccountCoinFuturesDetailsDict
from ..sub_account_usdt_futures_details import SubAccountUsdtFuturesDetails, SubAccountUsdtFuturesDetailsDict

SapiV2SubAccountFuturesAccountResponse: TypeAlias = Annotated[
    SubAccountCoinFuturesDetails | SubAccountUsdtFuturesDetails | Unknown, Field(union_mode="left_to_right")
]

SapiV2SubAccountFuturesAccountResponseDict: TypeAlias = (
    SubAccountCoinFuturesDetailsDict | SubAccountUsdtFuturesDetailsDict
)
