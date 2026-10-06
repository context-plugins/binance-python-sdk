from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

QueryMarginAccountSOpenOrdersUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _QueryMarginAccountSOpenOrdersUserDataError:
    def map(self, status_code: int, content: bytes) -> QueryMarginAccountSOpenOrdersUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


query_margin_account_s_open_orders_user_data_error_mapper: Final[
    ErrorMapper[QueryMarginAccountSOpenOrdersUserDataErrorBody]
] = _QueryMarginAccountSOpenOrdersUserDataError()
