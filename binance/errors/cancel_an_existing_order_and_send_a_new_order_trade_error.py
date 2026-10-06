from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

CancelAnExistingOrderAndSendANewOrderTradeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _CancelAnExistingOrderAndSendANewOrderTradeError:
    def map(self, status_code: int, content: bytes) -> CancelAnExistingOrderAndSendANewOrderTradeErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


cancel_an_existing_order_and_send_a_new_order_trade_error_mapper: Final[
    ErrorMapper[CancelAnExistingOrderAndSendANewOrderTradeErrorBody]
] = _CancelAnExistingOrderAndSendANewOrderTradeError()
