from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

CloseAListenKeyUserStreamErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _CloseAListenKeyUserStreamError:
    def map(self, status_code: int, content: bytes) -> CloseAListenKeyUserStreamErrorBody:
        match status_code:
            case 400:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


close_a_listen_key_user_stream_error_mapper: Final[
    ErrorMapper[CloseAListenKeyUserStreamErrorBody]
] = _CloseAListenKeyUserStreamError()
