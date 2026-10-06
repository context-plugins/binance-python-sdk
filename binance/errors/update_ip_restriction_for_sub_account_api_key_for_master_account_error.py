from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

UpdateIpRestrictionForSubAccountApiKeyForMasterAccountErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _UpdateIpRestrictionForSubAccountApiKeyForMasterAccountError:
    def map(self, status_code: int, content: bytes) -> UpdateIpRestrictionForSubAccountApiKeyForMasterAccountErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


update_ip_restriction_for_sub_account_api_key_for_master_account_error_mapper: Final[
    ErrorMapper[UpdateIpRestrictionForSubAccountApiKeyForMasterAccountErrorBody]
] = _UpdateIpRestrictionForSubAccountApiKeyForMasterAccountError()
