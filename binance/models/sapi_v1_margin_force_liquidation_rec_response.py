from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .row_sapi_v1_margin_force_liquidation_rec_response import (
    RowSapiV1MarginForceLiquidationRecResponse,
    RowSapiV1MarginForceLiquidationRecResponseDict,
)


class SapiV1MarginForceLiquidationRecResponse(SdkBaseModel):
    rows: list[RowSapiV1MarginForceLiquidationRecResponse]
    total: int


class SapiV1MarginForceLiquidationRecResponseDict(TypedDict):
    rows: list[RowSapiV1MarginForceLiquidationRecResponseDict]
    total: int
