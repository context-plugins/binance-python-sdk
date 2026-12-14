from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_data_sapi_v1_rebate_tax_query_response import (
    DataDataSapiV1RebateTaxQueryResponse,
    DataDataSapiV1RebateTaxQueryResponseDict,
)


class DataSapiV1RebateTaxQueryResponse(SdkBaseModel):
    page: int
    total_records: int = Field(alias="totalRecords")
    total_page_num: int = Field(alias="totalPageNum")
    data: list[DataDataSapiV1RebateTaxQueryResponse]


class DataSapiV1RebateTaxQueryResponseDict(TypedDict):
    page: int
    total_records: int
    total_page_num: int
    data: list[DataDataSapiV1RebateTaxQueryResponseDict]
