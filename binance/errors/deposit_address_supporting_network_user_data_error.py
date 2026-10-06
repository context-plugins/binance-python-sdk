from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

DepositAddressSupportingNetworkUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _DepositAddressSupportingNetworkUserDataError:
    def map(self, status_code: int, content: bytes) -> DepositAddressSupportingNetworkUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


deposit_address_supporting_network_user_data_error_mapper: Final[
    ErrorMapper[DepositAddressSupportingNetworkUserDataErrorBody]
] = _DepositAddressSupportingNetworkUserDataError()
