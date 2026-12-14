from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .order_report_api_v3_order_list_oco_response import (
    OrderReportApiV3OrderListOcoResponse,
    OrderReportApiV3OrderListOcoResponseDict,
)
from .order_without_orig_client_order_id import OrderWithoutOrigClientOrderId, OrderWithoutOrigClientOrderIdDict


class ApiV3OrderListOcoResponse(SdkBaseModel):
    order_list_id: int = Field(alias="orderListId")
    contingency_type: str = Field(alias="contingencyType")
    list_status_type: str = Field(alias="listStatusType")
    list_order_status: str = Field(alias="listOrderStatus")
    list_client_order_id: str = Field(alias="listClientOrderId")
    transaction_time: int = Field(alias="transactionTime")
    symbol: str
    orders: list[OrderWithoutOrigClientOrderId]
    order_reports: list[OrderReportApiV3OrderListOcoResponse] = Field(alias="orderReports")


class ApiV3OrderListOcoResponseDict(TypedDict):
    order_list_id: int
    contingency_type: str
    list_status_type: str
    list_order_status: str
    list_client_order_id: str
    transaction_time: int
    symbol: str
    orders: list[OrderWithoutOrigClientOrderIdDict]
    order_reports: list[OrderReportApiV3OrderListOcoResponseDict]
