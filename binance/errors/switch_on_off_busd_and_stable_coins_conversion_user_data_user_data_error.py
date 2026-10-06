from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

SwitchOnOffBusdAndStableCoinsConversionUserDataUserDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _SwitchOnOffBusdAndStableCoinsConversionUserDataUserDataError:
    def map(self, status_code: int, content: bytes) -> SwitchOnOffBusdAndStableCoinsConversionUserDataUserDataErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


switch_on_off_busd_and_stable_coins_conversion_user_data_user_data_error_mapper: Final[
    ErrorMapper[SwitchOnOffBusdAndStableCoinsConversionUserDataUserDataErrorBody]
] = _SwitchOnOffBusdAndStableCoinsConversionUserDataUserDataError()
