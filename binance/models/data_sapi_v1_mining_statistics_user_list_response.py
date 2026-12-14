from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .list_model import ListModel, ListModelDict


class DataSapiV1MiningStatisticsUserListResponse(SdkBaseModel):
    type_: str = Field(alias="type")
    user_name: str = Field(alias="userName")
    list_: list[ListModel] = Field(alias="list")


class DataSapiV1MiningStatisticsUserListResponseDict(TypedDict):
    type_: str
    user_name: str
    list_: list[ListModelDict]
