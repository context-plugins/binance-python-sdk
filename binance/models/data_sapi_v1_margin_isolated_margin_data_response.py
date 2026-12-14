from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataSapiV1MarginIsolatedMarginDataResponse(SdkBaseModel):
    coin: Optional[str] = UNSET
    daily_interest: Optional[str] = Field(default=UNSET, alias="dailyInterest")
    borrow_limit: Optional[str] = Field(default=UNSET, alias="borrowLimit")


class DataSapiV1MarginIsolatedMarginDataResponseDict(TypedDict):
    coin: NotRequired[str]
    daily_interest: NotRequired[str]
    borrow_limit: NotRequired[str]
