from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

SubAccountSpotAssetsSummaryForMasterAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _SubAccountSpotAssetsSummaryForMasterAccountError:
    def map(self, status_code: int, content: bytes) -> SubAccountSpotAssetsSummaryForMasterAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


sub_account_spot_assets_summary_for_master_account_error_mapper: Final[
    ErrorMapper[SubAccountSpotAssetsSummaryForMasterAccountErrorBody]
] = _SubAccountSpotAssetsSummaryForMasterAccountError()
