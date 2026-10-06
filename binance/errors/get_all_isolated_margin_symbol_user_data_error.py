from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetAllIsolatedMarginSymbolUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetAllIsolatedMarginSymbolUserDataError:
    def map(self, status_code: int, content: bytes) -> GetAllIsolatedMarginSymbolUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_all_isolated_margin_symbol_user_data_error_mapper: Final[
    ErrorMapper[GetAllIsolatedMarginSymbolUserDataErrorBody]
] = _GetAllIsolatedMarginSymbolUserDataError()
