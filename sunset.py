"""Render and the ECS product APIs share one retirement instant."""
from datetime import datetime

CLOSE_AT = datetime.fromisoformat("2027-01-25T20:00:00+08:00")


def is_closed():
    return datetime.now(CLOSE_AT.tzinfo) >= CLOSE_AT
