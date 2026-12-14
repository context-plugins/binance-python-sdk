from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..snapshot_futures import SnapshotFutures, SnapshotFuturesDict
from ..snapshot_margin import SnapshotMargin, SnapshotMarginDict
from ..snapshot_spot import SnapshotSpot, SnapshotSpotDict

SapiV1AccountSnapshotResponse: TypeAlias = Annotated[
    SnapshotSpot | SnapshotMargin | SnapshotFutures | Unknown, Field(union_mode="left_to_right")
]

SapiV1AccountSnapshotResponseDict: TypeAlias = SnapshotSpotDict | SnapshotMarginDict | SnapshotFuturesDict
