from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

CurrentAveragePriceErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _CurrentAveragePriceError:
    def map(self, status_code: int, content: bytes) -> CurrentAveragePriceErrorBody:
        match status_code:
            case 400:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


current_average_price_error_mapper: Final[ErrorMapper[CurrentAveragePriceErrorBody]] = _CurrentAveragePriceError()
