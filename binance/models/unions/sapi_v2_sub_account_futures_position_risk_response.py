from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..sub_account_coin_futures_position_risk import (
    SubAccountCoinFuturesPositionRisk,
    SubAccountCoinFuturesPositionRiskDict,
)
from ..sub_account_usdt_futures_position_risk import (
    SubAccountUsdtFuturesPositionRisk,
    SubAccountUsdtFuturesPositionRiskDict,
)

SapiV2SubAccountFuturesPositionRiskResponse: TypeAlias = Annotated[
    SubAccountUsdtFuturesPositionRisk | SubAccountCoinFuturesPositionRisk | Unknown, Field(union_mode="left_to_right")
]

SapiV2SubAccountFuturesPositionRiskResponseDict: TypeAlias = (
    SubAccountUsdtFuturesPositionRiskDict | SubAccountCoinFuturesPositionRiskDict
)
