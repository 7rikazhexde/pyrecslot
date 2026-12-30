"""The card with the times: one large countdown, or a list if there are several reservations."""

from collections.abc import Callable, Sequence

import flet as ft

from pyrecslot.gui.reservations import Entry
from pyrecslot.i18n import t
from pyrecslot.state import Status

NO_TIME = "--:--:--"
# The card keeps the height that it has with one countdown; on a short window it is lower.
LIST_HEIGHT = 148
SHORT_LIST_HEIGHT = 100
ROW_HEIGHT = 42


def format_remaining(seconds: int) -> str:
    """The seconds of the countdown as ``hh:mm:ss``."""
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def times_text(entry: Entry) -> str:
    """From when to when it records, short; the seconds only if there are any."""
    progress = entry.progress
    if progress.start_at is None or progress.stop_at is None:
        return ""
    start, stop = (
        f"{time:%H:%M:%S}" if time.second else f"{time:%H:%M}"
        for time in (progress.start_at, progress.stop_at)
    )
    if progress.stop_at.date() > progress.start_at.date():
        stop = t("gui.status.next_day", time=stop)
    return t("gui.status.range", start=start, stop=stop)


class _Row:
    """One reservation; its controls are kept and updated, so that the list does not flicker."""

    def __init__(self, number: int, on_stop: Callable[[int], None]) -> None:
        """Build the row of the reservation ``number``."""
        self.icon = ft.Icon(ft.Icons.SCHEDULE, size=16)
        self.label = ft.Text("", size=12, color=ft.Colors.ON_SURFACE_VARIANT)
        self.remaining = ft.Text(
            NO_TIME, size=20, weight=ft.FontWeight.W_500, font_family="Consolas"
        )
        self.times = ft.Text("", size=12, no_wrap=True)
        self.programs = ft.Text(
            "",
            size=11,
            color=ft.Colors.ON_SURFACE_VARIANT,
            max_lines=1,
            overflow=ft.TextOverflow.ELLIPSIS,
        )
        self.asked = False  # to stop
        self.button = ft.IconButton(
            ft.Icons.CLOSE,
            icon_size=18,
            on_click=lambda e: on_stop(number),
            style=ft.ButtonStyle(padding=4),
            width=32,
            height=32,
        )
        self.control = ft.Container(
            ft.Row(
                [
                    self.icon,
                    self.label,
                    self.remaining,
                    ft.Column(
                        [self.times, self.programs],
                        spacing=0,
                        expand=True,
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    self.button,
                ],
                spacing=8,
            ),
            height=ROW_HEIGHT,
            padding=ft.Padding.only(right=12),  # the scrollbar is there
        )

    def show(self, entry: Entry) -> None:
        """Show where the reservation is."""
        status, seconds = entry.progress.status, entry.progress.remaining_seconds
        recording = status is Status.RECORDING
        saving = status is Status.STOPPING
        self.icon.icon = (
            ft.Icons.FIBER_MANUAL_RECORD
            if recording
            else ft.Icons.SAVE
            if saving
            else ft.Icons.SCHEDULE
        )
        self.icon.color = ft.Colors.RED if recording else ft.Colors.PRIMARY
        key = "row_saving" if saving else "until_stop" if recording else "until_start"
        self.label.value = t(f"gui.status.{key}")
        self.remaining.value = NO_TIME if saving or seconds is None else format_remaining(seconds)
        self.times.value = times_text(entry)
        programs = t("gui.status.programs_separator").join(
            program.removesuffix(".exe") for program in dict.fromkeys(entry.programs)
        )
        without = t("gui.recorder.window" if entry.unnamed else "gui.status.whole_screen")
        self.programs.value = t(
            "gui.status.row",
            number=entry.number,
            programs=programs or without,
        )
        self.programs.tooltip = self.programs.value
        self.button.icon = ft.Icons.STOP if recording else ft.Icons.CLOSE
        self.button.tooltip = t(f"gui.status.{'stop' if recording else 'cancel'}_one")
        self.button.disabled = self.asked or saving or status is None


class ReservationList:
    """What the card shows for several reservations: a line for each, which scroll."""

    def __init__(self, on_stop: Callable[[int], None]) -> None:
        """Build an empty list.

        Args:
            on_stop: Called with the number of the reservation to stop or cancel.
        """
        self._on_stop = on_stop
        self._rows: dict[int, _Row] = {}
        self.title = ft.Text("", size=12, color=ft.Colors.ON_SURFACE_VARIANT)
        self.list = ft.Column(
            [],
            spacing=4,
            scroll=ft.ScrollMode.ALWAYS,
            expand=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        )
        self.control = ft.Column([self.title, self.list], spacing=4)

    def show(self, entries: Sequence[Entry]) -> None:
        """Bring the list up to date; ``entries`` are in their order."""
        waiting = sum(entry.progress.status in (None, Status.WAITING) for entry in entries)
        self.title.value = t(
            "reservation.count",
            count=len(entries),
            recording=len(entries) - waiting,
            waiting=waiting,
        )
        rows = {}
        for entry in entries:
            row = self._rows.get(entry.number) or _Row(entry.number, self._stop)
            row.show(entry)
            rows[entry.number] = row
        if list(rows) != list(self._rows):
            self.list.controls = [row.control for row in rows.values()]
        self._rows = rows

    def clear(self) -> None:
        """Forget the rows, as a number is used again once no reservation is left."""
        self._rows = {}
        self.list.controls = []

    def _stop(self, number: int) -> None:
        """Ask for one reservation to stop, once."""
        row = self._rows.get(number)
        if row is None or row.asked:
            return
        row.asked = row.button.disabled = True
        self._on_stop(number)
