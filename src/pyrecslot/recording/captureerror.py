"""Why pyrecslot cannot record a window or a display itself."""

from pyrecslot.i18n import catalog, t


class CaptureError(RuntimeError):
    """Nothing can be recorded, or the recording could not be saved.

    Attributes:
        key: The message under ``error.capture``.
        values: What is filled into the message.
    """

    def __init__(self, key: str, **values: object) -> None:
        """Make the error for the message ``key``, with ``values`` filled in."""
        self.key = key
        self.values = values
        super().__init__(self.reason())

    def reason(self) -> str:
        """Why, in the display language."""
        return t(f"error.capture.{self.key}", **self.values)

    def reason_en(self) -> str:
        """Why, in English (log lines stay in English)."""
        return catalog("en")[f"error.capture.{self.key}"].format(**self.values)
