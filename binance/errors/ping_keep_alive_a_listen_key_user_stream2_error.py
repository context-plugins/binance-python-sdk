from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

PingKeepAliveAListenKeyUserStream2ErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _PingKeepAliveAListenKeyUserStream2Error:
    def map(self, status_code: int, content: bytes) -> PingKeepAliveAListenKeyUserStream2ErrorBody:
        match status_code:
            case 400:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


ping_keep_alive_a_listen_key_user_stream2_error_mapper: Final[
    ErrorMapper[PingKeepAliveAListenKeyUserStream2ErrorBody]
] = _PingKeepAliveAListenKeyUserStream2Error()
