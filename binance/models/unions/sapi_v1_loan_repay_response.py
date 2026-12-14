from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..repayment_info import RepaymentInfo, RepaymentInfoDict
from ..repayment_info2 import RepaymentInfo2, RepaymentInfo2Dict

SapiV1LoanRepayResponse: TypeAlias = Annotated[
    RepaymentInfo | RepaymentInfo2 | Unknown, Field(union_mode="left_to_right")
]

SapiV1LoanRepayResponseDict: TypeAlias = RepaymentInfoDict | RepaymentInfo2Dict
