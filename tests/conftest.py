"""Existing compatibility tests exercise the final day of the transition."""
from datetime import datetime

import pytest

import sunset


@pytest.fixture(autouse=True)
def transition_clock(monkeypatch):
    class Clock(datetime):
        instant = datetime.fromisoformat("2027-01-25T11:59:59+00:00")

        @classmethod
        def now(cls, tz=None):
            return cls.instant.astimezone(tz)

    monkeypatch.setattr(sunset, "datetime", Clock)
    return Clock
