from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .future_position_risk_vo import FuturePositionRiskVo, FuturePositionRiskVoDict


class SubAccountUsdtFuturesPositionRisk(SdkBaseModel):
    future_position_risk_vos: list[FuturePositionRiskVo] = Field(alias="futurePositionRiskVos")


class SubAccountUsdtFuturesPositionRiskDict(TypedDict):
    future_position_risk_vos: list[FuturePositionRiskVoDict]
