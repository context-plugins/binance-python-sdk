from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

ApiV3UiKlinesResponse: TypeAlias = Annotated[str | int | Unknown, Field(union_mode="left_to_right")]

ApiV3UiKlinesResponseDict: TypeAlias = str | int
