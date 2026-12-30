"""Clock abstraction so that waiting logic can be tested without real time."""

import time
from datetime import datetime
from typing import Protocol


class Clock(Protocol):
    """The time as pyrecslot reads it and waits for it."""

    def now(self) -> datetime:
        """Return the current local time as an aware datetime."""
        ...

    def sleep(self, seconds: float) -> None:
        """Wait for ``seconds``."""
        ...


class SystemClock:
    """The clock of the computer."""

    def now(self) -> datetime:
        """Return the current local time as an aware datetime."""
        return datetime.now().astimezone()

    def sleep(self, seconds: float) -> None:
        """Wait for ``seconds``."""
        time.sleep(seconds)
