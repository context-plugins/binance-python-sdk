from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .asset_allocation_sapi_v1_lending_auto_invest_index_user_summary_response import (
    AssetAllocationSapiV1LendingAutoInvestIndexUserSummaryResponse,
    AssetAllocationSapiV1LendingAutoInvestIndexUserSummaryResponseDict,
)
from .detail_sapi_v1_lending_auto_invest_index_user_summary_response import (
    DetailSapiV1LendingAutoInvestIndexUserSummaryResponse,
    DetailSapiV1LendingAutoInvestIndexUserSummaryResponseDict,
)


class SapiV1LendingAutoInvestIndexUserSummaryResponse(SdkBaseModel):
    index_id: int = Field(alias="indexId")
    total_invested_in_usd: str = Field(alias="totalInvestedInUSD")
    current_invested_in_usd: str = Field(alias="currentInvestedInUSD")
    """current invest"""

    pnl_in_usd: str = Field(alias="pnlInUSD")
    """PNL of the plan in USD based on current amount"""

    roi: str
    """ROI of the plan based on current amount"""

    asset_allocation: list[AssetAllocationSapiV1LendingAutoInvestIndexUserSummaryResponse] = Field(
        alias="assetAllocation"
    )
    details: list[DetailSapiV1LendingAutoInvestIndexUserSummaryResponse]


class SapiV1LendingAutoInvestIndexUserSummaryResponseDict(TypedDict):
    index_id: int
    total_invested_in_usd: str
    current_invested_in_usd: str
    pnl_in_usd: str
    roi: str
    asset_allocation: list[AssetAllocationSapiV1LendingAutoInvestIndexUserSummaryResponseDict]
    details: list[DetailSapiV1LendingAutoInvestIndexUserSummaryResponseDict]
