from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

QueryEnabledIsolatedMarginAccountLimitUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _QueryEnabledIsolatedMarginAccountLimitUserDataError:
    def map(self, status_code: int, content: bytes) -> QueryEnabledIsolatedMarginAccountLimitUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


query_enabled_isolated_margin_account_limit_user_data_error_mapper: Final[
    ErrorMapper[QueryEnabledIsolatedMarginAccountLimitUserDataErrorBody]
] = _QueryEnabledIsolatedMarginAccountLimitUserDataError()
