from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ChangePlanStatusErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ChangePlanStatusError:
    def map(self, status_code: int, content: bytes) -> ChangePlanStatusErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


change_plan_status_error_mapper: Final[ErrorMapper[ChangePlanStatusErrorBody]] = _ChangePlanStatusError()
