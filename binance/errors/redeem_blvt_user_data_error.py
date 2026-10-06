from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

RedeemBlvtUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _RedeemBlvtUserDataError:
    def map(self, status_code: int, content: bytes) -> RedeemBlvtUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


redeem_blvt_user_data_error_mapper: Final[ErrorMapper[RedeemBlvtUserDataErrorBody]] = _RedeemBlvtUserDataError()
