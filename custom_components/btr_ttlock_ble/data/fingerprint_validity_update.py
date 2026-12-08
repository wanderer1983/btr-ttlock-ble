"""The outcome of verifying a fingerprint validity update against the lock."""

from __future__ import annotations

from typing import TypedDict


class TtlockBleFingerprintValidityUpdate(TypedDict):
    """Report the verified changes that need explanation in the sidebar."""

    past_start_removed: bool
    end_expired: bool
