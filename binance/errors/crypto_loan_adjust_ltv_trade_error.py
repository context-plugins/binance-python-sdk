from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

CryptoLoanAdjustLtvTradeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _CryptoLoanAdjustLtvTradeError:
    def map(self, status_code: int, content: bytes) -> CryptoLoanAdjustLtvTradeErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


crypto_loan_adjust_ltv_trade_error_mapper: Final[
    ErrorMapper[CryptoLoanAdjustLtvTradeErrorBody]
] = _CryptoLoanAdjustLtvTradeError()
