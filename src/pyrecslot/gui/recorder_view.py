"""The part of the form that chooses the recorder, and what pyrecslot itself records and where."""

import time
from collections.abc import Callable, Mapping, Sequence

import flet as ft

from pyrecslot import config as config_module
from pyrecslot.config import (
    FFMPEG,
    NVIDIA,
    SCREENCAPTUREKIT,
    RecorderConfig,
    default_recorder,
    recorders,
)
from pyrecslot.gui.session import FormError, FormValues
from pyrecslot.home import hide_home
from pyrecslot.i18n import t
from pyrecslot.recording import x11
from pyrecslot.recording.captureerror import CaptureError
from pyrecslot.recording.portal import TokenStore, on_wayland
from pyrecslot.recording.programsound import playing_programs
from pyrecslot.recording.sckrecord import check_allowed, mac_screen
from pyrecslot.recording.screens import (
    Display,
    Displays,
    Window,
    Windows,
    WindowTarget,
    list_displays,
    list_windows,
)
from pyrecslot.recording.severalwindows import MOST_WINDOWS, mixed_programs

# How often the list of windows is read again.
REFRESH_SECONDS = 1.0
TITLE_LENGTH = 60
DISPLAY = "display"
WINDOW = "window"
SOUND_ON = "on"
SOUND_OFF = "off"
WHOLE_PC = "*"  # no program has this name
OWN_PROGRAMS = ("flet.exe", "flet", "pyrecslot")  # Windows, then macOS
RECORDER_NAMES = {
    NVIDIA: "NVIDIA App",
    FFMPEG: "ffmpeg",
    SCREENCAPTUREKIT: "ScreenCaptureKit",
}


def chosen(selector: ft.SegmentedButton) -> str:
    """The value of the one segment that is chosen.

    Flet holds a list until the user changes the choice, and a set from then on (Flet 1.2).
    """
    return next(iter(selector.selected))


def window_text(window: Window) -> str:
    """How a window is named in the list: its program, its title and its size."""
    title = window.title
    if len(title) > TITLE_LENGTH:
        title = title[: TITLE_LENGTH - 1] + "…"
    program = window.program
    if program.lower().endswith(".exe"):
        program = program[:-4]
    name = f"{program}: {title}" if program else title
    if window.minimized:
        # macOS does not tell a minimized window from one on another desktop.
        away = "hidden" if config_module.on_mac() else "minimized"
        return t(f"gui.recorder.{away}", name=name)
    return t("gui.recorder.window_size", name=name, width=window.width, height=window.height)


def mac_sources() -> tuple[Windows, Displays]:
    """The lists on a Mac.

    They raise CaptureError if pyrecslot may not look at the screen. macOS is made to ask the user
    at most once, not each time the list is read again.

    Returns:
        What lists the windows, and what lists the displays.
    """
    screen = mac_screen()
    refused: list[CaptureError] = []

    def check() -> None:
        """Check the permission; a refusal is remembered."""
        # A program must be started again to get the permission, so the answer stays.
        if refused:
            raise refused[0]
        try:
            check_allowed(screen)
        except CaptureError as exc:
            refused.append(exc)
            raise

    def windows() -> list[Window]:
        """The windows, if pyrecslot may see them."""
        check()
        return screen.windows()

    def displays() -> list[Display]:
        """The displays, if pyrecslot may see them."""
        check()
        return screen.displays()

    return windows, displays


def system_sources() -> tuple[Windows, Displays]:
    """What lists the windows and displays of this system."""
    if config_module.on_mac():
        return mac_sources()
    if on_wayland():  # it tells no program; the dialog of the desktop lets the user choose
        return list, list
    if config_module.on_linux():
        return x11.list_windows, x11.list_displays
    return list_windows, list_displays


class _Choice:
    """One of the windows to record: its list, and the button that takes it away."""

    def __init__(
        self, on_select: Callable[["_Choice"], None], on_remove: Callable[["_Choice"], None]
    ) -> None:
        """Build the list without a choice."""
        self.chosen: Window | None = None
        self.closed = False
        self.dropdown = ft.Dropdown(
            label=t("gui.recorder.window"),
            dense=True,
            expand=True,
            text_size=13,
            tooltip=t("gui.recorder.window_hint"),
            on_select=lambda e: on_select(self),
        )
        self.remove = ft.IconButton(
            ft.Icons.CLOSE,
            icon_size=18,
            tooltip=t("gui.recorder.remove_window"),
            visible=False,
            on_click=lambda e: on_remove(self),
        )
        self.control = ft.Row([self.dropdown, self.remove], spacing=4)

    def show_reserved(self, number: int, waiting: bool) -> bool:
        """Gray the list out, as a reservation has the window.

        Returns:
            Whether anything changed.
        """
        label = t(f"gui.recorder.reserved_{'waiting' if waiting else 'recording'}", number=number)
        if self.dropdown.disabled and self.dropdown.label == label:
            return False
        self.dropdown.label = label
        self.dropdown.disabled = self.remove.disabled = self.remove.visible = True
        self.remove.icon = ft.Icons.LOCK_OUTLINE
        self.remove.tooltip = t("gui.recorder.reserved_hint")
        return True

    def release(self) -> None:
        """Make the list usable again."""
        self.dropdown.disabled = self.remove.disabled = False
        self.remove.icon = ft.Icons.CLOSE
        self.remove.tooltip = t("gui.recorder.remove_window")

    def offer(self, windows: Sequence[Window]) -> None:
        """Offer the open windows, and follow the chosen one."""
        options = [
            ft.DropdownOption(
                key=str(window.handle),
                text=window_text(window),
                # On a Mac it may be a window in full screen, which has a desktop of its own.
                disabled=window.minimized and not config_module.on_mac(),
            )
            for window in windows
        ]
        chosen = self.chosen
        if chosen is not None:
            now_there = next((w for w in windows if w.handle == chosen.handle), None)
            self.closed = now_there is None
            if now_there is not None:
                self.chosen = now_there  # its title may have changed
            else:
                name = window_text(chosen)
                options.insert(
                    0, ft.DropdownOption(key=str(chosen.handle), text=name, disabled=True)
                )
        self.dropdown.options = options


class _SoundChoice(_Choice):
    """A window that the dialog of a Wayland desktop asks for: only its sound is chosen here."""

    def __init__(
        self, on_select: Callable[["_Choice"], None], on_remove: Callable[["_Choice"], None]
    ) -> None:
        """Build the list with the sound of the whole PC chosen."""
        super().__init__(on_select, on_remove)
        self.chosen = _named("")
        self.dropdown.value = WHOLE_PC
        self.dropdown.tooltip = t("gui.recorder.window_sound_hint")

    def offer_programs(self, programs: Sequence[str]) -> None:
        """Offer the programs that play something, and keep the chosen one."""
        chosen = self.chosen.program if self.chosen is not None else ""
        names = sorted({*programs, chosen} - {""}, key=str.lower)
        self.dropdown.options = [
            ft.DropdownOption(key=WHOLE_PC, text=t("gui.recorder.sound_pc")),
            *(ft.DropdownOption(key=name, text=name) for name in names),
        ]


def _named(program: str) -> Window:
    """A window of which only the program is known, or not even that."""
    return Window(0, "", program, 0)


class RecorderPanel:
    """The controls that choose the recorder and what it records, and their state."""

    def __init__(
        self,
        config: RecorderConfig,
        *,
        selector_width: int,
        on_event: Callable[[str], None],
        on_change: Callable[[], None],
        on_pick_folder: Callable[[ft.Event[ft.IconButton]], object],
        windows: Windows | None = None,
        displays: Displays | None = None,
        monotonic: Callable[[], float] = time.monotonic,
        tokens: TokenStore | None = None,
        playing: Callable[[], list[str]] = playing_programs,
    ) -> None:
        """Build the controls.

        Args:
            config: The settings of the recorder.
            selector_width: The width of the selectors, as in the rest of the form.
            on_event: Logs what the user does.
            on_change: Called when the form must be laid out anew.
            on_pick_folder: Has the user choose the folder.
            windows: Lists the windows; None for those of this system.
            displays: Lists the displays; None for those of this system.
            monotonic: A clock that never goes back.
            tokens: Keeps what was chosen in the dialog of a Linux desktop.
            playing: Lists the programs that play something, for a Linux desktop with the dialog.
        """
        self._on_event = on_event
        self._on_change = on_change
        if windows is None or displays is None:
            windows, displays = system_sources()
        self._by_dialog = on_wayland()
        self._tokens = tokens or TokenStore()
        self._windows = windows
        self._displays = displays
        self._problem = ""  # why nothing can be listed
        self._monotonic = monotonic
        self._next_refresh = 0.0
        self._shown: list[Window] | None = None
        self._playing = playing
        self._programs: list[str] | None = None  # as shown

        self.recorder = ft.Dropdown(
            label=t("gui.recorder.recorder"),
            value=config.name,
            options=[
                ft.DropdownOption(key=name, text=RECORDER_NAMES[name]) for name in recorders()
            ],
            dense=True,
            expand=True,
            text_size=13,
            on_select=self._select_recorder,
        )
        self.kind = ft.SegmentedButton(
            segments=[
                ft.Segment(value=DISPLAY, label=ft.Text(t("gui.recorder.whole_screen"))),
                ft.Segment(value=WINDOW, label=ft.Text(t("gui.recorder.window"))),
            ],
            selected=[DISPLAY],
            on_change=self._select_kind,
            width=selector_width,
        )
        self.display = ft.Dropdown(
            label=t("gui.recorder.display"), dense=True, expand=True, text_size=13
        )
        # The windows of the next reservation, and those that reservations have, by their number.
        self._choices = [self._new_choice()]
        self._reserved: dict[int, list[_Choice]] = {}
        self._choice_rows = ft.Column([self._choices[0].control], spacing=8)
        self.mixed_note = ft.Text("", size=12, color=ft.Colors.TERTIARY, expand=True)
        self.mixed_row = ft.Row(
            [ft.Icon(ft.Icons.WARNING_AMBER, size=18, color=ft.Colors.TERTIARY), self.mixed_note],
            spacing=8,
            visible=False,
        )
        self.add_window = ft.TextButton(
            t("gui.recorder.add_window"), icon=ft.Icons.ADD, on_click=self._add_window
        )
        self.add_row = ft.Row([self.add_window])
        self.windows_box = ft.Column(
            [self._choice_rows, self.mixed_row, self.add_row],
            spacing=8,
            visible=False,
        )
        self.dialog_note = ft.Text(
            size=12, color=ft.Colors.ON_SURFACE_VARIANT, expand=True, visible=False
        )
        self.choose_again = ft.TextButton(
            t("gui.recorder.choose_again"), visible=False, on_click=self._forget_screen
        )
        self.window_error = ft.Text("", color=ft.Colors.ERROR, size=12, visible=False)
        self.sound = ft.Dropdown(
            label=t("gui.recorder.sound"),
            value=SOUND_ON if config.sound else SOUND_OFF,
            on_select=self._select_sound,
            dense=True,
            expand=True,
            text_size=13,
        )
        self.mute = ft.Checkbox(
            label=t("gui.recorder.mute"),
            value=config.mute,
            tooltip=t("gui.recorder.mute_hint"),
            visible=config_module.on_mac(),
        )
        self.folder = ft.TextField(
            label=t("gui.form.recording_folder"),
            value=hide_home(str(config.save_folder)),
            dense=True,
            expand=True,
        )
        self._usual_folder = config.save_folder  # recordings go there if the field is empty
        self.folder_note = ft.Text(size=12, color=ft.Colors.ON_SURFACE_VARIANT)
        self.show_folder_note()
        self.display_row = ft.Row([self.display])
        title = ft.Text(t("gui.recorder.source"), size=12, color=ft.Colors.ON_SURFACE_VARIANT)
        # A row of its own for the name of the window, which is long.
        self.source = ft.Column(
            [
                title,
                ft.Row([self.kind, self.sound], spacing=12),
                self.display_row,
                self.windows_box,
                ft.Row([self.dialog_note, self.choose_again], visible=self._by_dialog),
                self.window_error,
                self.mute,
            ],
            spacing=8,
        )
        self.folder_row = ft.Column(
            [
                ft.Row(
                    [
                        self.folder,
                        ft.IconButton(
                            ft.Icons.FOLDER_OPEN,
                            tooltip=t("gui.pick_folder"),
                            on_click=on_pick_folder,  # type: ignore[arg-type]
                        ),
                    ]
                ),
                self.folder_note,
            ],
            spacing=4,
        )
        self._refresh_displays()
        self._layout()

    def _new_choice(self) -> _Choice:
        """An empty list for one more window."""
        kind = _SoundChoice if self._by_dialog else _Choice
        return kind(self._select_window, self._remove_window)

    @property
    def window(self) -> ft.Dropdown:
        """The list of the first window."""
        return self._all_choices[0].dropdown

    @property
    def _all_choices(self) -> list[_Choice]:
        """The lists of all windows, those of reservations first."""
        reserved = [choice for choices in self._reserved.values() for choice in choices]
        return [*reserved, *self._choices]

    @property
    def _with_several(self) -> bool:
        """Whether several windows can be recorded at the same time."""
        return self._with_window and self.recorder.value == config_module.several_recorder()

    @property
    def records_itself(self) -> bool:
        """Whether pyrecslot starts the recording itself, which is so without NVIDIA App."""
        return self.recorder.value != NVIDIA

    @property
    def _with_window(self) -> bool:
        """Whether a window is recorded, not a display."""
        return chosen(self.kind) == WINDOW

    def fill(self, values: FormValues) -> FormValues:
        """Put the choices into ``values``.

        Raises:
            FormError: No window can be recorded.
        """
        values.recorder = self.recorder.value or default_recorder()
        if not self.records_itself:
            return values
        values.sound = self.sound.value != SOUND_OFF
        values.mute = bool(self.mute.value) if config_module.on_mac() else None
        values.save_dir = self.folder.value or ""
        if self._by_dialog:
            if self._with_window:
                if not self._choices:
                    raise FormError(t("form.error.add_window"))
                programs = [choice.chosen.program for choice in self._choices if choice.chosen]
                values.window, *values.more_windows = [WindowTarget("", p) for p in programs]
            return values
        if not self._with_window:
            if self._problem:
                raise FormError(self._problem)
            values.display = int(self.display.value or 0)
            return values
        self.refresh(force=True)
        if self._problem:
            raise FormError(self._problem)
        if not self._choices:
            raise FormError(t("form.error.add_window"))
        targets = []
        for choice in self._choices:
            window = choice.chosen
            if window is None:  # an empty list; it can stay for the next reservation
                continue
            if choice.closed:
                raise FormError(t("gui.recorder.closed"))
            targets.append(
                WindowTarget(window.title, window.program, window.handle, pid=window.pid)
            )
        if not targets:
            raise FormError(t("form.error.no_window"))
        if len({target.handle for target in targets}) < len(targets):
            raise FormError(t("form.error.same_window"))
        values.window, *values.more_windows = targets
        return values

    def reserve(self, number: int) -> None:
        """Gray out the chosen windows, as a reservation has them now.

        They stay in sight, and the next reservation is made without them. Empty lists are left
        for the next one.

        Args:
            number: The number of the reservation.
        """
        taken = [choice for choice in self._choices if choice.chosen is not None]
        if not self._with_several or not taken:
            return
        self._reserved[number] = taken
        self._choices = [choice for choice in self._choices if choice.chosen is None]
        for choice in self._reserved[number]:
            choice.show_reserved(number, waiting=True)
        self._choices_changed()

    def follow(self, waiting: Mapping[int, bool]) -> None:
        """Show how far the reservations are, and let go of the windows of those that ended.

        The windows of an ended one can be chosen again if no others are chosen for the next
        reservation; else their lists go away.

        Args:
            waiting: For each reservation whether it still waits for its start, by its number.
        """
        ended = [number for number in self._reserved if number not in waiting]
        for number in ended:
            choices = self._reserved.pop(number)
            if not self._choices:
                self._choices = choices
                for choice in choices:
                    choice.release()
        if ended:
            self._choices_changed()
        for number, choices in self._reserved.items():
            for choice in choices:
                choice.show_reserved(number, waiting[number])

    def apply_config(self, before: RecorderConfig, after: RecorderConfig) -> None:
        """Follow new settings where the form still shows the old ones."""
        if self.recorder.value == before.name:
            self.recorder.value = after.name
        if (self.sound.value == SOUND_ON) == before.sound:
            self.sound.value = SOUND_ON if after.sound else SOUND_OFF
        if bool(self.mute.value) == before.mute:
            self.mute.value = after.mute
        if self.folder.value == hide_home(str(before.save_folder)):
            self.folder.value = hide_home(str(after.save_folder))
        self._usual_folder = after.save_folder
        self.show_folder_note()
        self._layout()

    def show_folder_note(self) -> None:
        """Say below the field for the folder where recordings go while it is empty."""
        path = hide_home(str(self._usual_folder))
        self.folder_note.value = t("gui.form.recording_folder_empty", path=path)
        self.folder_note.visible = not self.folder.value

    def refresh(self, force: bool = False) -> bool:
        """Follow windows being opened and closed.

        Args:
            force: Look now, even if the last look was a moment ago.

        Returns:
            Whether the list changed.
        """
        if self._by_dialog:  # a screen may have been chosen since
            before_note = self.dialog_note.value
            self._show_dialog_note()
            return self._refresh_programs(force) or self.dialog_note.value != before_note
        if not self.records_itself or not self._with_window:
            return False
        now = self._monotonic()
        if not force and now < self._next_refresh:
            return False
        self._next_refresh = now + REFRESH_SECONDS
        before, self._problem = self._problem, ""
        try:
            windows = [w for w in self._windows() if not _is_own(w)]
        except CaptureError as exc:
            self._problem = exc.reason()
            self._show_note()
            return self._problem != before
        # By name: the front-to-back order would change with every click.
        windows.sort(key=lambda w: (w.program.lower(), w.title.lower(), w.handle))
        if windows == self._shown and not before:
            return False
        self._shown = windows
        for choice in self._all_choices:
            choice.offer(windows)
        self._show_note()
        return True

    def _refresh_programs(self, force: bool) -> bool:
        """Follow which programs play something, where only their sound is chosen."""
        now = self._monotonic()
        if not self._with_window or (not force and now < self._next_refresh):
            return False
        self._next_refresh = now + REFRESH_SECONDS
        programs = self._playing()
        if programs == self._programs and not force:
            return False
        self._programs = programs
        for choice in self._all_choices:
            if isinstance(choice, _SoundChoice):
                choice.offer_programs(programs)
        return True

    def _show_note(self) -> None:
        """What stands in the way of recording the choice, if anything does."""
        note, color = self._problem, ft.Colors.ERROR
        chosen = [c for c in self._choices if c.chosen is not None] if self._with_window else []
        if not note and any(choice.closed for choice in chosen):
            note = self._about([c for c in chosen if c.closed], t("gui.recorder.closed"))
        elif not note and config_module.on_mac():
            hidden = [c for c in chosen if c.chosen is not None and c.chosen.minimized]
            if hidden:
                note = self._about(hidden, t("gui.recorder.show_it"))
                color = ft.Colors.TERTIARY
        self.window_error.value = note
        self.window_error.color = color
        self.window_error.visible = bool(note)
        self._show_mixed_sound()

    def _about(self, choices: list[_Choice], note: str) -> str:
        """``note`` with the names of the lists it is about, if there are several."""
        if len(self._choices) == 1:
            return note
        names = t("gui.status.programs_separator").join(
            choice.dropdown.label for choice in choices if isinstance(choice.dropdown.label, str)
        )
        return f"{names}: {note}"

    def _show_mixed_sound(self) -> None:
        """Warn of windows of the same program, whose sound is mixed."""
        mixed = mixed_programs([choice.chosen for choice in self._choices if choice.chosen])
        self.mixed_note.value = "\n".join(
            t(
                "gui.recorder.mixed_two" if count == 2 else "gui.recorder.mixed_more",
                program=program.removesuffix(".exe"),
                count=count,
            )
            for program, count in mixed.items()
        )
        with_sound = self.sound.value != SOUND_OFF
        self.mixed_row.visible = bool(mixed) and with_sound and self._with_several

    def _show_choices(self) -> None:
        """Name the lists of windows, and show the buttons that they need."""
        several = len(self._choices) > 1
        for number, choice in enumerate(self._choices, 1):
            name = "window_sound" if self._by_dialog else "window"
            choice.dropdown.label = (
                t(f"gui.recorder.{name}_number", number=number)
                if several
                else t(f"gui.recorder.{name}")
            )
            choice.remove.visible = several or bool(self._reserved)
        rows = [choice.control for choice in self._all_choices]
        if self._choice_rows.controls != rows:
            self._choice_rows.controls = list(rows)
        self.add_row.visible = self.add_window.visible = self._with_several
        full = len(self._choices) >= MOST_WINDOWS
        self.add_window.disabled = full
        self.add_window.tooltip = (
            t("gui.recorder.most_windows", count=MOST_WINDOWS) if full else None
        )

    def _refresh_displays(self) -> None:
        """Bring the list of displays up to date."""
        self._problem = ""
        try:
            displays = self._displays()
        except CaptureError as exc:
            self._problem = exc.reason()
            displays = []
        self.display.options = [
            ft.DropdownOption(
                key=str(display.number),
                text=t(
                    "gui.recorder.main_display" if display.primary else "gui.recorder.display_size",
                    number=display.number,
                    width=display.width,
                    height=display.height,
                ),
            )
            for display in displays
        ]
        main = next((d for d in displays if d.primary), displays[0] if displays else None)
        if self.display.value not in {str(d.number) for d in displays}:
            self.display.value = str(main.number) if main is not None else None

    def _layout(self) -> None:
        """Show the controls that the choices need."""
        for control in (self.source, self.folder_row):
            control.visible = self.records_itself
        self.display.visible = not self._with_window and not self._by_dialog
        self.display_row.visible = self.display.visible
        self.window.visible = self.windows_box.visible = self._with_window
        if not self._with_several:
            del self._choices[1:]
        self._show_choices()
        if self._by_dialog:
            self._show_dialog_note()
        self._show_note()
        self._show_sound_hint()
        self._follow_sound()
        what = "sound_programs" if len(self._choices) > 1 else "sound_program"
        if not self._with_window:
            what = "sound_pc"
        elif self._by_dialog:
            what = "sound_chosen"
        self.sound.options = [
            ft.DropdownOption(key=SOUND_ON, text=t(f"gui.recorder.{what}")),
            ft.DropdownOption(key=SOUND_OFF, text=t("gui.recorder.no_sound")),
        ]

    def _show_dialog_note(self) -> None:
        """When the dialog of the desktop asks what to record."""
        known = not self._with_window and bool(self._tokens.read())
        which = "same_screen" if known else "screen"
        if self._with_window:
            which = "windows" if len(self._choices) > 1 else "window"
        self.dialog_note.value = t(f"gui.recorder.dialog_{which}")
        self.dialog_note.visible = True
        self.choose_again.visible = known

    def _forget_screen(self, e: ft.Event[ft.TextButton]) -> None:
        """Have the desktop ask again what to record."""
        self._on_event("choose the screen again")
        self._tokens.forget()
        self._show_dialog_note()
        self._on_change()

    def _show_sound_hint(self) -> None:
        """Explain which sound is recorded where that is not obvious."""
        # Windows gives the sound per program, which nobody would guess from "This program".
        # With the dialog of a Linux desktop, each window has a hint of its own.
        everything = not self._with_window and not config_module.with_hotkey()
        per_program = self._with_window and not self._by_dialog
        hint = t("gui.recorder.sound_hint") if per_program else None
        if hint is None and everything and self.sound.value == SOUND_ON:
            hint = t("gui.recorder.sound_all_hint")
        self.sound.tooltip = hint

    def _select_sound(self, e: ft.Event[ft.Dropdown]) -> None:
        """Follow the choice of the sound."""
        self._show_mixed_sound()
        self._show_sound_hint()
        self._follow_sound()
        self._on_change()

    def _follow_sound(self) -> None:
        """Gray out the lists that choose a sound while none is recorded."""
        if self._by_dialog:
            for choice in self._choices:
                choice.dropdown.disabled = self.sound.value == SOUND_OFF

    def _changed(self) -> None:
        """Follow another recorder or another kind of source."""
        self._refresh_displays()
        self._shown = None
        self.refresh(force=True)
        self._layout()
        self._on_change()

    def _select_recorder(self, e: ft.Event[ft.Dropdown]) -> None:
        """Follow the choice of the recorder."""
        self._on_event(f"recorder: {self.recorder.value}")
        self._changed()

    def _select_kind(self, e: ft.Event[ft.SegmentedButton]) -> None:
        """Follow the choice between a window and a display."""
        self._on_event(f"record: {chosen(self.kind)}")
        self._changed()

    def _select_window(self, choice: _Choice) -> None:
        """Follow the choice of a window."""
        handle = choice.dropdown.value
        if self._by_dialog:
            choice.chosen = _named("" if handle in (None, WHOLE_PC) else str(handle))
            self._show_mixed_sound()
            self._on_change()
            return
        choice.chosen = next(
            (w for w in self._shown or [] if str(w.handle) == handle), choice.chosen
        )
        self._shown = None  # drops the entry of a closed window
        self.refresh(force=True)
        self._on_change()

    def _add_window(self, e: ft.Event[ft.TextButton]) -> None:
        """Offer one more window to record at the same time."""
        if len(self._choices) >= MOST_WINDOWS:
            return
        self._on_event("button: add window")
        self._choices.append(self._new_choice())
        self._choices_changed()

    def _remove_window(self, choice: _Choice) -> None:
        """Take one of several windows away."""
        if choice not in self._choices or len(self._all_choices) == 1:
            return
        self._on_event("button: remove window")
        self._choices.remove(choice)
        self._choices_changed()

    def _choices_changed(self) -> None:
        """Lay the lists of windows out anew."""
        self._shown = None
        self._layout()
        self.refresh(force=True)
        self._on_change()


def _is_own(window: Window) -> bool:
    """Whether it is the window of pyrecslot itself."""
    return window.program.lower() in OWN_PROGRAMS and window.title == "pyrecslot"
