from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .manager_sub_transfer_history_vo_sapi_v1_managed_subaccount_query_trans_log_response import (
    ManagerSubTransferHistoryVoSapiV1ManagedSubaccountQueryTransLogResponse,
    ManagerSubTransferHistoryVoSapiV1ManagedSubaccountQueryTransLogResponseDict,
)


class SapiV1ManagedSubaccountQueryTransLogResponse(SdkBaseModel):
    count: int
    manager_sub_transfer_history_vos: list[
        ManagerSubTransferHistoryVoSapiV1ManagedSubaccountQueryTransLogResponse
    ] = Field(alias="managerSubTransferHistoryVos")


class SapiV1ManagedSubaccountQueryTransLogResponseDict(TypedDict):
    count: int
    manager_sub_transfer_history_vos: list[ManagerSubTransferHistoryVoSapiV1ManagedSubaccountQueryTransLogResponseDict]
