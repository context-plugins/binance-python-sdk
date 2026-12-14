from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_sapi_v1_rebate_tax_query_response import (
    DataSapiV1RebateTaxQueryResponse,
    DataSapiV1RebateTaxQueryResponseDict,
)


class SapiV1RebateTaxQueryResponse(SdkBaseModel):
    status: str
    type_: str = Field(alias="type")
    code: str
    data: DataSapiV1RebateTaxQueryResponse


class SapiV1RebateTaxQueryResponseDict(TypedDict):
    status: str
    type_: str
    code: str
    data: DataSapiV1RebateTaxQueryResponseDict
