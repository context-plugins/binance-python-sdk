from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

SubAccountSpotAssetsSummaryForMasterAccount2ErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _SubAccountSpotAssetsSummaryForMasterAccount2Error:
    def map(self, status_code: int, content: bytes) -> SubAccountSpotAssetsSummaryForMasterAccount2ErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


sub_account_spot_assets_summary_for_master_account2_error_mapper: Final[
    ErrorMapper[SubAccountSpotAssetsSummaryForMasterAccount2ErrorBody]
] = _SubAccountSpotAssetsSummaryForMasterAccount2Error()
