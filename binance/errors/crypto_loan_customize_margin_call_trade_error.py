from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

CryptoLoanCustomizeMarginCallTradeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _CryptoLoanCustomizeMarginCallTradeError:
    def map(self, status_code: int, content: bytes) -> CryptoLoanCustomizeMarginCallTradeErrorBody:
        match status_code:
            case 400 | 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


crypto_loan_customize_margin_call_trade_error_mapper: Final[
    ErrorMapper[CryptoLoanCustomizeMarginCallTradeErrorBody]
] = _CryptoLoanCustomizeMarginCallTradeError()
