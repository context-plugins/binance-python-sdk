from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

SubscribeEthStakingV2TradeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _SubscribeEthStakingV2TradeError:
    def map(self, status_code: int, content: bytes) -> SubscribeEthStakingV2TradeErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


subscribe_eth_staking_v2_trade_error_mapper: Final[
    ErrorMapper[SubscribeEthStakingV2TradeErrorBody]
] = _SubscribeEthStakingV2TradeError()
