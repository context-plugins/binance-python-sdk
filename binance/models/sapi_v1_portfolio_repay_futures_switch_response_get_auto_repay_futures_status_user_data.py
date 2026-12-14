from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SapiV1PortfolioRepayFuturesSwitchResponseGetAutoRepayFuturesStatusUserData(SdkBaseModel):
    auto_repay: bool = Field(alias="autoRepay")


class SapiV1PortfolioRepayFuturesSwitchResponseGetAutoRepayFuturesStatusUserDataDict(TypedDict):
    auto_repay: bool
