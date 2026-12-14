from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .list_sapi_v1_dci_product_positions_response import (
    ListSapiV1DciProductPositionsResponse,
    ListSapiV1DciProductPositionsResponseDict,
)


class SapiV1DciProductPositionsResponse(SdkBaseModel):
    total: int
    list_: list[ListSapiV1DciProductPositionsResponse] = Field(alias="list")


class SapiV1DciProductPositionsResponseDict(TypedDict):
    total: int
    list_: list[ListSapiV1DciProductPositionsResponseDict]
