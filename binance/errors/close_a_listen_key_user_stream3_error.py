from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

CloseAListenKeyUserStream3ErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _CloseAListenKeyUserStream3Error:
    def map(self, status_code: int, content: bytes) -> CloseAListenKeyUserStream3ErrorBody:
        match status_code:
            case 400:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


close_a_listen_key_user_stream3_error_mapper: Final[
    ErrorMapper[CloseAListenKeyUserStream3ErrorBody]
] = _CloseAListenKeyUserStream3Error()
