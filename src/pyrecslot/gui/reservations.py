"""The reservations of the window: one, or several with times of their own.

Nothing here imports Flet, so it can be tested without the GUI package.
"""

import re
import time
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from pyrecslot import config as config_module
from pyrecslot.cli.app import GalleryReader
from pyrecslot.clock import Clock, SystemClock
from pyrecslot.config import Config
from pyrecslot.cropping.crop import CropQueue
from pyrecslot.discord.notify import Notifier
from pyrecslot.discord.report import Active, Report, build_several_report
from pyrecslot.gui.session import (
    FFMPEG_RECORDER,
    FormError,
    FormValues,
    GuiPrompter,
    Progress,
    RunSession,
    Video,
    VideoBatch,
    plan_video_jobs,
)
from pyrecslot.i18n import t
from pyrecslot.recording.sckshared import SharedMac
from pyrecslot.recording.screens import WindowTarget
from pyrecslot.recording.severalwindows import MOST_WINDOWS, sound_source
from pyrecslot.reservation.runner import Outcome, Runner
from pyrecslot.reservation.several import SharedSpace, SharedStore
from pyrecslot.state import StateStore, Status

_TITLE_SHOWN = 20  # characters of the title of a window in an error
_STAMP = re.compile(r"^(\[[^\]]*\] )?")


@dataclass(frozen=True)
class Finished:
    """How a reservation ended.

    Attributes:
        outcome: The result, or None after an unexpected error.
        error: What went wrong, for the user.
        name: What the reservation is called, if there were several.
        dry_run: Whether it only tried.
    """

    outcome: Outcome | None
    error: str | None = None
    name: str = ""
    dry_run: bool = False


@dataclass(frozen=True)
class Entry:
    """A reservation that waits or records, for the card with the times.

    Attributes:
        number: Its number, from 1.
        progress: Where it is.
        programs: The programs of its windows, as far as they are known.
        unnamed: Whether it has windows of which no program is known.
    """

    number: int
    progress: Progress
    programs: tuple[str, ...] = ()
    unnamed: bool = False


def _window_name(target: WindowTarget) -> str:
    """What an error calls a window: its program and the start of its title."""
    title = target.title
    if len(title) > _TITLE_SHOWN:
        title = f"{title[:_TITLE_SHOWN].rstrip()}…"
    return f"{target.program}: {title}" if target.program else title


class _Reservation:
    """One reservation and the session that runs it."""

    def __init__(self, number: int, session: RunSession, form: FormValues) -> None:
        """Set up the reservation that ``form`` describes."""
        self.number = number
        self.session = session
        self.form = form
        self.several = False  # whether there ever was another one at the same time
        self.planned: tuple[datetime, datetime] | None = None

    @property
    def name(self) -> str:
        """What it is called while there are several; empty else."""
        return t("reservation.name", number=self.number) if self.several else ""

    @property
    def shareable(self) -> bool:
        """Whether others may run at the same time."""
        return self.form.recorder == config_module.several_recorder()

    @property
    def programs(self) -> tuple[str, ...]:
        """The programs of its windows, as far as they are known."""
        return tuple(target.program for target in self.form.windows if target.program)

    def times(self) -> tuple[datetime, datetime] | None:
        """When it starts and stops, as far as that is known."""
        progress = self.session.progress()
        if progress.start_at is not None and progress.stop_at is not None:
            return progress.start_at, progress.stop_at
        return self.planned


class Reservations:
    """Runs the reservations of the window, and the processing of videos."""

    def __init__(
        self,
        config: Config,
        *,
        on_line: Callable[[str], None],
        on_finish: Callable[[Finished], None],
        prompter: GuiPrompter,
        store: StateStore | None = None,
        clock: Clock | None = None,
        gallery_reader: GalleryReader | None = None,
        crop_queue: CropQueue | None = None,
        mac: SharedMac | None = None,
    ) -> None:
        """Set up without a reservation.

        Args:
            config: The settings.
            on_line: Called with each line of the log, on the thread of a run.
            on_finish: Called with how a run ended, on its thread.
            prompter: Asks the user.
            store: Holds what other pyrecslot processes see.
            clock: Tells the time and waits.
            gallery_reader: Reads the folder of NVIDIA App.
            crop_queue: Crops and resizes the videos.
            mac: The screen and the speakers of a Mac.
        """
        self._config = config
        self._on_line = on_line
        self._on_finish = on_finish
        self._prompter = prompter
        self._clock = clock or SystemClock()
        self._gallery_reader = gallery_reader
        self._store = SharedStore(store or StateStore())
        self._mac = mac or SharedMac()
        self._space = SharedSpace()
        self._last = 0  # the number of the newest reservation
        self._all: list[_Reservation] = []  # also those that are over, for the list of videos
        # Crops continue while the next run waits or records.
        self.crop_queue = crop_queue or CropQueue()

    def update_config(self, config: Config) -> None:
        """Use new settings from the next reservation on."""
        self._config = config

    @property
    def _active(self) -> list[_Reservation]:
        """The reservations that wait or record."""
        return [one for one in self._all if one.session.running]

    @property
    def running(self) -> bool:
        """Whether a reservation waits or records."""
        return bool(self._active)

    @property
    def count(self) -> int:
        """How many reservations wait or record."""
        return len(self._active)

    @property
    def newest(self) -> int:
        """The number of the reservation that was made last; 0 before the first."""
        return self._last

    @property
    def can_add(self) -> bool:
        """Whether another reservation can be made now."""
        return all(one.shareable for one in self._active)

    # --------------------------------------------------------- the reservations

    def start(self, form: FormValues) -> str:
        """Check the form and start a reservation.

        Returns:
            What the user should know about it; empty if there is nothing.

        Raises:
            FormError: The input is wrong, or it does not go together with the others.
        """
        active = self._active
        # A number is not used again while others run, as notifications have named it.
        number = self._last + 1 if active else 1
        session = RunSession(
            self._config,
            on_line=lambda line: self._on_line(self._marked(one, line)),
            on_finish=lambda outcome, error: self._on_finish(
                Finished(outcome, error, one.name, form.dry_run)
            ),
            prompter=self._prompter,
            store=self._store.share(number),
            clock=self._clock,
            gallery_reader=self._gallery_reader,
            crop_queue=self.crop_queue,
            mac=self._mac,
            shared_space=self._space,
            label=lambda: one.name,
        )
        one = _Reservation(number, session, form)
        if active and not (one.shareable and self.can_add):
            raise FormError(t("form.error.running"))
        overlapping: list[_Reservation] = []

        def check(runner: Runner) -> None:
            """Look whether it goes together with the others."""
            schedule = runner.options.schedule
            begin = max(schedule.start_key_at, self._clock.now())
            one.planned = begin, schedule.stop_at_for(begin)
            overlapping.extend(self._fitting(one, active))
            one.several = bool(active)
            for other in active:
                other.several = True

        session.start(form, check)
        self._last = number
        self._all = [old for old in self._all if old.session.running or old.session.videos()]
        self._all.append(one)
        return self._mixed_sound(one, overlapping)

    @staticmethod
    def _fitting(one: _Reservation, others: list[_Reservation]) -> list[_Reservation]:
        """Check a reservation against those at overlapping times.

        Returns:
            Those that overlap.

        Raises:
            FormError: It cannot be recorded at the same time.
        """
        assert one.planned is not None
        windows = one.form.windows
        if len(windows) > MOST_WINDOWS:
            raise FormError(t("form.error.too_many_windows", count=MOST_WINDOWS))
        handles = [target.handle for target in windows if target.handle]
        if len(set(handles)) < len(handles):
            raise FormError(t("form.error.same_window"))
        begin, end = one.planned
        overlapping = []
        for other in others:
            times = other.times()
            if times is None or not (begin < times[1] and times[0] < end):
                continue
            overlapping.append((other, times))
            if not windows or not other.form.windows:
                raise FormError(t("form.error.whole_screen", number=other.number))
            theirs = {target.handle for target in other.form.windows}
            taken = [target for target in windows if target.handle and target.handle in theirs]
            if taken:
                key = "window_taken" if len(windows) == 1 else "window_taken_of_several"
                name = ", ".join(_window_name(target) for target in taken)
                raise FormError(t(f"form.error.{key}", number=other.number, window=name))
        # The most at once is reached when one of them starts.
        for moment in [begin, *(max(begin, times[0]) for _, times in overlapping)]:
            at_once = len(windows) + sum(
                len(other.form.windows)
                for other, times in overlapping
                if times[0] <= moment < times[1]
            )
            if at_once > MOST_WINDOWS:
                raise FormError(
                    t(
                        "form.error.windows_at_once",
                        most=MOST_WINDOWS,
                        time=f"{moment:%H:%M:%S}",
                        count=at_once,
                    )
                )
        return [other for other, _ in overlapping]

    @staticmethod
    def _mixed_sound(one: _Reservation, others: list[_Reservation]) -> str:
        """Say which programs others record too, if the sound of their windows is mixed."""
        own = {sound_source(target) for target in one.form.windows} - {""}
        both = [
            target.program.removesuffix(".exe")
            for other in others
            if one.form.sound or other.form.sound
            for target in other.form.windows
            if sound_source(target) in own
        ]
        return "\n".join(
            t("gui.log.mixed_sound", program=program) for program in dict.fromkeys(both)
        )

    @staticmethod
    def _marked(one: _Reservation, line: str) -> str:
        """A line of the log, with the number of the reservation if there are several."""
        return _STAMP.sub(rf"\g<0>#{one.number} ", line, count=1) if one.several else line

    def stop(self) -> None:
        """Ask all reservations to stop."""
        for one in self._active:
            one.session.stop()

    def stop_one(self, number: int) -> None:
        """Ask one reservation to stop."""
        for one in self._active:
            if one.number == number:
                one.session.stop()

    def wait(self, timeout: float | None = None) -> None:
        """Wait until all have ended, or for ``timeout`` seconds."""
        deadline = None if timeout is None else time.monotonic() + timeout
        for one in self._active:
            left = None if deadline is None else max(0.0, deadline - time.monotonic())
            one.session.wait(left)

    def entries(self) -> list[Entry]:
        """The reservations for the card: those that record first, by their next time."""
        found = [
            Entry(
                one.number,
                one.session.progress(),
                one.programs,
                unnamed=bool(one.form.windows) and not one.programs,
            )
            for one in self._active
        ]

        def order(entry: Entry) -> tuple[int, float, int]:
            """Recording by the stop, then waiting by the start."""
            progress = entry.progress
            waiting = progress.status in (None, Status.WAITING)
            when = progress.start_at if waiting else progress.stop_at
            return int(waiting), when.timestamp() if when else 0.0, entry.number

        return sorted(found, key=order)

    # --------------------------------------------------------------- the videos

    def videos(self) -> list[Video]:
        """The recordings for the list, in the order of their reservations."""
        return [
            video.of(one.number if one.session.running else 0)
            for one in self._all
            for video in one.session.videos()
        ]

    def clear_finished(self) -> None:
        """Take the finished videos out of the list; the files stay."""
        self.crop_queue.forget_finished()
        self._all = self._active

    def process_videos(
        self,
        target: str,
        crop_preset: str,
        resize_width: str,
        notifier: Notifier | None = None,
    ) -> int:
        """Queue crop/resize jobs for existing videos.

        They share the queue with after-recording jobs, so they run one at a time at low priority
        and can run while a reservation waits or records.

        Args:
            target: The path of a video or a folder, as typed.
            crop_preset: The name of a preset; "" for no crop.
            resize_width: The new width, as typed; "" to keep the size.
            notifier: Gets a start notification now and one per finished video; it is closed
                after the last one.

        Returns:
            How many were queued.

        Raises:
            FormError: The input is wrong.
        """
        jobs = plan_video_jobs(target, crop_preset, resize_width, self._config)
        batch = VideoBatch(self._on_line, notifier, self._clock, len(jobs), crop_preset.strip())
        batch.notify_start(jobs, Path(target.strip()).name)
        for planned in jobs:
            job = self.crop_queue.with_free_output(planned)
            self._on_line(f"VIDEO queued {job.source.name} -> {job.output} ({job.describe()})")
            self.crop_queue.submit(job, lambda line: self._on_line(f"VIDEO {line}"), batch.report)
        return len(jobs)

    # --------------------------------------------------------------- /status

    def report(self, last_result: str = "") -> Report:
        """The answer to ``/status``; takes a few seconds while recording, and changes nothing."""
        active = self._active
        if len(active) > 1:
            known = [
                Active(one.number, state, tuple(one.session.growing_files))
                for one in active
                if (state := self._store.state(one.number)) is not None
            ]
            if len(known) > 1:
                return build_several_report(
                    known,
                    self._clock.now(),
                    recorder=FFMPEG_RECORDER,
                    watch_dir=active[0].session.watch_dir,
                    jobs=self.crop_queue.snapshot(),
                )
        session = (
            active[0].session
            if active
            else RunSession(
                self._config,
                on_line=self._on_line,
                on_finish=lambda outcome, error: None,
                prompter=self._prompter,
                store=self._store.store,
                clock=self._clock,
                gallery_reader=self._gallery_reader,
                crop_queue=self.crop_queue,
            )
        )
        return session.report(last_result)
