from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RowSapiV1MarginInterestHistoryResponse(SdkBaseModel):
    isolated_symbol: str = Field(alias="isolatedSymbol")
    asset: str
    interest: str
    interest_accured_time: int = Field(alias="interestAccuredTime")
    interest_rate: str = Field(alias="interestRate")
    principal: str
    type_: str = Field(alias="type")


class RowSapiV1MarginInterestHistoryResponseDict(TypedDict):
    isolated_symbol: str
    asset: str
    interest: str
    interest_accured_time: int
    interest_rate: str
    principal: str
    type_: str
