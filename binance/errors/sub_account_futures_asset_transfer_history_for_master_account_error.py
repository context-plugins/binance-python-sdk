from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

SubAccountFuturesAssetTransferHistoryForMasterAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _SubAccountFuturesAssetTransferHistoryForMasterAccountError:
    def map(self, status_code: int, content: bytes) -> SubAccountFuturesAssetTransferHistoryForMasterAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


sub_account_futures_asset_transfer_history_for_master_account_error_mapper: Final[
    ErrorMapper[SubAccountFuturesAssetTransferHistoryForMasterAccountErrorBody]
] = _SubAccountFuturesAssetTransferHistoryForMasterAccountError()
