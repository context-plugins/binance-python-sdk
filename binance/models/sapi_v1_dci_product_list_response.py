from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .list_sapi_v1_dci_product_list_response import (
    ListSapiV1DciProductListResponse,
    ListSapiV1DciProductListResponseDict,
)


class SapiV1DciProductListResponse(SdkBaseModel):
    total: int
    list_: list[ListSapiV1DciProductListResponse] = Field(alias="list")


class SapiV1DciProductListResponseDict(TypedDict):
    total: int
    list_: list[ListSapiV1DciProductListResponseDict]
