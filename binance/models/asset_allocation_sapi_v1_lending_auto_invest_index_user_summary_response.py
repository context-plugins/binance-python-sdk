from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssetAllocationSapiV1LendingAutoInvestIndexUserSummaryResponse(SdkBaseModel):
    target_asset: str = Field(alias="targetAsset")
    """for pie chart"""

    allocation: str


class AssetAllocationSapiV1LendingAutoInvestIndexUserSummaryResponseDict(TypedDict):
    target_asset: str
    allocation: str
