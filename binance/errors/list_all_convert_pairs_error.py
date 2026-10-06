from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ListAllConvertPairsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ListAllConvertPairsError:
    def map(self, status_code: int, content: bytes) -> ListAllConvertPairsErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


list_all_convert_pairs_error_mapper: Final[ErrorMapper[ListAllConvertPairsErrorBody]] = _ListAllConvertPairsError()
