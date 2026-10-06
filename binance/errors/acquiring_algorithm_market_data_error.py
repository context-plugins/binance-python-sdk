from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

AcquiringAlgorithmMarketDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _AcquiringAlgorithmMarketDataError:
    def map(self, status_code: int, content: bytes) -> AcquiringAlgorithmMarketDataErrorBody:
        match status_code:
            case 400:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


acquiring_algorithm_market_data_error_mapper: Final[
    ErrorMapper[AcquiringAlgorithmMarketDataErrorBody]
] = _AcquiringAlgorithmMarketDataError()
