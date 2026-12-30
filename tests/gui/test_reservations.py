"""Tests for several reservations of the window at overlapping times, on a Mac.

The reservations run in their real threads, with a screen that is made up and a clock that is 60
times as fast: a minute takes a second.
"""

import os
import re
import threading
import time
from collections.abc import Callable
from datetime import datetime, timedelta
from pathlib import Path

import pytest

from pyrecslot.config import Config
from pyrecslot.discord.notify import Notification
from pyrecslot.gui.reservations import Finished, Reservations
from pyrecslot.gui.session import (
    FormError,
    FormValues,
    GuiPrompter,
    line_level,
    line_source,
    split_link,
)
from pyrecslot.i18n import t
from pyrecslot.recording.captureerror import CaptureError
from pyrecslot.recording.sckrecord import Picture
from pyrecslot.recording.sckshared import SharedMac
from pyrecslot.recording.screens import Display, Window, WindowTarget
from pyrecslot.reservation.runner import Outcome
from pyrecslot.state import RunState, StateStore, Status
from tests.conftest import JST, PATIENCE, T0
from tests.recording.test_sckrecord import MAIN, FakeScreen

pytestmark = pytest.mark.usefixtures("mac")

SPEED = 60
SAFARI = Window(1, "one", "Safari", 10, 1280, 720)
CHROME = Window(2, "two", "Google Chrome", 20, 1280, 720)
BRAVE = Window(3, "three", "Brave Browser", 30, 1280, 720)
SECOND = Window(4, "four", "Safari", 10, 1280, 720)
PLAYER = Window(5, "five", "QuickTime Player", 50, 1280, 720)
ALL = [SAFARI, CHROME, BRAVE, SECOND, PLAYER]


class FastClock:
    """A clock that begins at 20:59 and is faster than a real one.

    A slow machine can need seconds, which are minutes here, before a recording begins. A test in
    which a time must not pass before something happened holds the clock until then.
    """

    def __init__(self) -> None:
        """Start the clock."""
        self._begin = time.monotonic()
        self._limit: float | None = None

    def _passed(self) -> float:
        """The seconds of this clock since 20:59, if nothing held it."""
        return (time.monotonic() - self._begin) * SPEED

    def now(self) -> datetime:
        """The time of this clock."""
        limit = self._limit
        passed = self._passed() if limit is None else min(self._passed(), limit)
        return T0 + timedelta(seconds=passed)

    def hold(self, time_of_day: str) -> None:
        """Go on, but stand still at this time, such as ``21:00:30``."""
        self.go()
        at = datetime.combine(T0.date(), datetime.strptime(time_of_day, "%H:%M:%S").time(), JST)
        self._limit = (at - T0).total_seconds()

    def go(self) -> None:
        """Go on from where the clock stands."""
        if self._limit is not None:
            self._begin += max(0.0, self._passed() - self._limit) / SPEED
            self._limit = None

    def sleep(self, seconds: float) -> None:
        """Wait, in the time of this clock."""
        time.sleep(seconds / SPEED)


class Stream:
    """A recording that writes a small file and notes when it begins and ends."""

    def __init__(self, screen: "Mac", window: Window | Display, path: Path) -> None:
        """Set up the recording of ``window``."""
        self.screen, self.window, self.path = screen, window, path
        self.over = False

    def start(self) -> None:
        """Begin, or refuse."""
        if self.window.handle in self.screen.refused:
            raise CaptureError("window_missing")
        assert not self.path.exists(), "another recording has this file"
        self.path.write_bytes(b"video of %d" % self.window.handle)
        self.screen.note("start", self.window.handle)

    def ended(self) -> bool:
        """Whether the window was closed."""
        return self.over or self.window.handle in self.screen.closed

    def problem(self) -> str | None:
        """Never a problem."""
        return None

    def stop(self) -> bool:
        """End it; the file is complete."""
        self.screen.note("stop", self.window.handle)
        return True


class Mac(FakeScreen):
    """A Mac with five windows, on which several can be recorded."""

    def __init__(self) -> None:
        """Set up the windows."""
        super().__init__()
        self.open_windows = list(ALL)
        self.refused: set[int] = set()
        self.closed: set[int] = set()
        self.events: list[tuple[str, int]] = []
        self.muted: list[str] = []

    def note(self, what: str, handle: int) -> None:
        """Keep what happened."""
        self.events.append((what, handle))

    def picture(self, source: Window | Display) -> Picture:
        """A light picture."""
        return self.pictures[0]

    def open(self, source: Window | Display, path: Path, sound: bool) -> Stream:  # type: ignore[override]
        """A recording of its own for each window."""
        return Stream(self, source, path)


class Speakers:
    """The speakers of the Mac."""

    def __init__(self, mac: Mac) -> None:
        """Set up speakers that are on."""
        self._mac = mac

    def start(self) -> bool:
        """Note that they are silent."""
        self._mac.muted.append("off")
        return True

    def stop(self) -> bool:
        """Note that they are on again."""
        self._mac.muted.append("on")
        return True


class Desk:
    """The reservations as the window holds them, with everything around them replaced."""

    def __init__(self, folder: Path) -> None:
        """Set up without a reservation."""
        self.folder = folder / "videos"
        self.mac = Mac()
        self.lines: list[str] = []
        self.finished: list[Finished] = []
        self.store = StateStore(folder / "state")
        self.clock = FastClock()
        self.all = Reservations(
            Config(),
            on_line=self.lines.append,
            on_finish=self.finished.append,
            prompter=GuiPrompter(lambda request: None, lambda request: None),
            store=self.store,
            clock=self.clock,
            mac=SharedMac(lambda: self.mac, lambda: Speakers(self.mac)),
        )

    def add(self, *windows: Window, start: str = "", end: str = "23:00", **values: object) -> str:
        """Make a reservation for ``windows``, or for the whole screen."""
        targets = [WindowTarget(w.title, w.program, w.handle) for w in windows]
        form = FormValues(
            start_now=not start,
            start_time=start,
            use_duration=False,
            end_time=end,
            recorder="screencapturekit",
            window=targets[0] if targets else None,
            more_windows=targets[1:],
            save_dir=str(self.folder),
        )
        for name, value in values.items():
            setattr(form, name, value)
        return self.all.start(form)

    def until(self, reached: Callable[[], bool]) -> None:
        """Wait until something is so."""
        deadline = time.monotonic() + PATIENCE
        while not reached():
            assert time.monotonic() < deadline, "\n".join(self.lines)
            time.sleep(0.01)

    def recording(self) -> set[int]:
        """The handles of the windows that are recorded now."""
        now: set[int] = set()
        for what, handle in list(self.mac.events):
            (now.add if what == "start" else now.discard)(handle)
        return now

    def statuses(self) -> dict[int, Status | None]:
        """Where each reservation is."""
        return {entry.number: entry.progress.status for entry in self.all.entries()}

    def end(self) -> None:
        """Stop everything, and wait."""
        self.all.stop()
        self.all.wait(PATIENCE)
        assert not self.all.running

    @property
    def files(self) -> list[str]:
        """What the videos in the folder show, by their names."""
        return [p.read_bytes().decode() for p in sorted(self.folder.rglob("*.mp4"))]


@pytest.fixture
def window(tmp_path: Path) -> Desk:
    """Reservations on a Mac that is made up."""
    return Desk(tmp_path)


class TestOne:
    """A single reservation, which must be as it always was."""

    def test_the_file_the_log_and_the_state(self, window: Desk) -> None:
        """Checks: one reservation from now, stopped.
        Expected: a name without a number, a log without a number, one state with no others, and
            nothing left afterwards.
        """
        window.add(SAFARI)
        window.until(lambda: window.statuses() == {1: Status.RECORDING})
        state = window.store.read()
        assert state is not None and state.others == 0
        assert [video.number for video in window.all.videos()] == [1]
        window.end()
        assert window.finished == [Finished(Outcome.STOPPED)]
        (video,) = window.folder.iterdir()
        assert re.fullmatch(r"pyrecslot 2026-12-11 \d\d\.\d\d\.\d\d\.mp4", video.name)
        assert not any("#" in line for line in window.lines)
        assert window.store.read() is None and not window.store.stop_requested()

    def test_a_stop_from_the_command_line(self, window: Desk) -> None:
        """Checks: the stop request that ``pyrecslot stop`` makes.
        Expected: the recording ends as usual.
        """
        window.add(SAFARI)
        window.until(lambda: window.recording() == {1})
        window.store.request_stop()
        window.all.wait(PATIENCE)
        assert window.finished == [Finished(Outcome.STOPPED)]

    def test_another_pyrecslot_is_running(self, window: Desk) -> None:
        """Checks: a reservation of another process.
        Expected: refused, with its number.
        """
        window.store.write(
            RunState(os.getppid(), Status.WAITING, T0, T0 + timedelta(hours=1), None, "", "", T0)
        )
        with pytest.raises(FormError, match=str(os.getppid())):
            window.add(SAFARI)
        assert not window.all.running

    def test_nothing_else_beside_nvidia(
        self, window: Desk, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Checks: a second reservation where pyrecslot is not on a Mac.
        Expected: refused as before.
        """
        window.add(SAFARI)
        monkeypatch.setattr("pyrecslot.config.on_mac", lambda: False)
        assert not window.all.can_add
        with pytest.raises(FormError, match=t("form.error.running")):
            window.add(CHROME)
        monkeypatch.setattr("pyrecslot.config.on_mac", lambda: True)
        window.end()


class TestTogether:
    """Reservations at overlapping times."""

    def test_each_has_its_own_times(self, window: Desk) -> None:
        """Checks: one from now to 21:01, one from 21:00 to 21:02.
        Expected: each starts and ends at its time, the second goes on when the first ends, and
            each file shows its own window.
        """
        window.clock.hold("20:59:30")
        window.add(SAFARI, end="21:01")
        window.add(CHROME, start="21:00", end="21:02")
        window.until(lambda: window.recording() == {1})
        assert window.statuses()[2] in (None, Status.WAITING)
        window.clock.hold("21:00:30")
        window.until(lambda: window.recording() == {1, 2})
        window.clock.hold("21:01:30")
        window.until(lambda: window.recording() == {2})
        assert window.all.running
        window.clock.go()
        window.all.wait(PATIENCE)
        assert window.mac.events == [("start", 1), ("start", 2), ("stop", 1), ("stop", 2)]
        assert [one.outcome for one in window.finished] == [Outcome.COMPLETED] * 2
        assert [one.name for one in window.finished] == ["予約 1", "予約 2"]
        assert sorted(window.files) == ["video of 1", "video of 2"]

    def test_the_first_is_not_disturbed_by_a_stop(self, window: Desk) -> None:
        """Checks: three recordings; the second is stopped, then another one is cancelled while
            it waits.
        Expected: only these end; the others go on until all are stopped.
        """
        window.add(SAFARI)
        window.add(CHROME)
        window.add(BRAVE)
        window.add(PLAYER, start="22:00")
        window.until(lambda: window.recording() == {1, 2, 3})
        window.all.stop_one(2)
        window.until(lambda: window.all.count == 3)
        assert window.recording() == {1, 3}
        window.all.stop_one(4)
        window.until(lambda: window.all.count == 2)
        assert window.recording() == {1, 3}
        assert [one.outcome for one in window.finished] == [Outcome.STOPPED, Outcome.CANCELLED]
        window.end()
        assert len(window.files) == 3 and not window.recording()

    def test_the_same_second(self, window: Desk) -> None:
        """Checks: three reservations that start at the same second in the same folder.
        Expected: three files, none of them written twice (the stream would refuse).
        """
        for one in (SAFARI, CHROME, BRAVE):
            window.add(one, start="21:00")
        window.until(lambda: window.recording() == {1, 2, 3})
        window.end()
        assert sorted(window.files) == ["video of 1", "video of 2", "video of 3"]

    def test_only_its_own_files_are_moved(self, window: Desk, tmp_path: Path) -> None:
        """Checks: two reservations with folders of their own for the finished videos; the first
            ends while the second still records into the same folder.
        Expected: the first takes only its own file, and the file of the second goes to its own
            folder later.
        """
        first, second = tmp_path / "first", tmp_path / "second"
        window.clock.hold("21:00:30")
        window.add(SAFARI, end="21:01", output_dir=str(first))
        window.add(CHROME, start="21:00", end="21:02", output_dir=str(second))
        window.until(lambda: window.recording() == {1, 2})
        window.clock.go()
        window.all.wait(PATIENCE)
        assert [p.read_bytes() for p in first.iterdir()] == [b"video of 1"]
        assert [p.read_bytes() for p in second.iterdir()] == [b"video of 2"]
        assert window.files == []
        assert {video.path.parent for video in window.all.videos()} == {first, second}

    def test_one_that_cannot_start(self, window: Desk) -> None:
        """Checks: the window of the second cannot be recorded.
        Expected: an error with its number, and the first goes on.
        """
        window.mac.refused.add(2)
        window.add(SAFARI)
        window.add(CHROME)
        window.until(lambda: bool(window.finished))
        assert window.finished[0].outcome is Outcome.FAILED and window.finished[0].error
        assert window.finished[0].name == "予約 2"
        window.until(lambda: window.recording() == {1})
        window.end()
        assert window.files == ["video of 1"]

    def test_a_window_is_closed(self, window: Desk) -> None:
        """Checks: the window of the first is closed while both record.
        Expected: its recording is saved and said to have ended early; the second goes on.
        """
        window.add(SAFARI)
        window.add(CHROME)
        window.until(lambda: window.recording() == {1, 2})
        window.mac.closed.add(1)
        window.until(lambda: window.all.count == 1)
        assert window.finished[0].outcome is Outcome.ENDED_EARLY
        assert window.recording() == {2}
        window.end()
        assert sorted(window.files) == ["video of 1", "video of 2"]

    def test_one_with_an_unexpected_error(
        self, window: Desk, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Checks: a recording whose end raises something unforeseen.
        Expected: it is reported, and the other one is saved.
        """
        stop = Stream.stop

        def broken(self: Stream) -> bool:
            """Fail for the first window."""
            if self.window.handle == 1:
                raise RuntimeError("unforeseen")
            return stop(self)

        monkeypatch.setattr(Stream, "stop", broken)
        window.clock.hold("20:59:30")
        window.add(SAFARI, end="21:00")
        window.add(CHROME, end="21:01")
        window.until(lambda: window.recording() == {1, 2})
        window.clock.go()
        window.all.wait(PATIENCE)
        outcomes = {one.name: one.outcome for one in window.finished}
        assert outcomes == {"予約 1": None, "予約 2": Outcome.COMPLETED}
        assert window.store.read() is None

    def test_a_stop_right_after_the_start(self, window: Desk) -> None:
        """Checks: all are asked to stop in the moment they were made.
        Expected: no request is lost: everything ends.
        """
        for one in (SAFARI, CHROME, BRAVE):
            window.add(one)
        window.end()
        assert len(window.finished) == 3 and not window.recording()

    def test_a_stop_from_the_command_line_is_for_all(self, window: Desk) -> None:
        """Checks: the stop request that ``pyrecslot stop`` makes, with two recordings.
        Expected: both end, and nothing is left in the folder of the state.
        """
        window.add(SAFARI)
        window.add(CHROME)
        window.until(lambda: window.recording() == {1, 2})
        state = window.store.read()
        assert state is not None and state.others == 1
        window.store.request_stop()
        window.all.wait(PATIENCE)
        assert not window.all.running
        assert window.store.read() is None and not window.store.stop_requested()

    def test_the_numbers(self, window: Desk) -> None:
        """Checks: the second ends and another is made; then all end and one more is made.
        Expected: no number twice while others run; from 1 again afterwards.
        """
        window.add(SAFARI)
        window.add(CHROME)
        window.until(lambda: window.recording() == {1, 2})
        window.all.stop_one(2)
        window.until(lambda: window.all.count == 1)
        window.add(BRAVE)
        assert set(window.statuses()) == {1, 3}
        window.end()
        window.add(BRAVE)
        assert set(window.statuses()) == {1}
        window.end()
        assert window.finished[-1].name == ""

    def test_the_speakers(self, window: Desk) -> None:
        """Checks: two that mute the Mac and one that does not, ending one after the other.
        Expected: the sound is off once and comes back once, with the last that wants it off.
        """
        window.add(SAFARI, mute=True)
        window.add(CHROME, mute=True)
        window.add(BRAVE, mute=False)
        window.until(lambda: window.recording() == {1, 2, 3})
        window.until(lambda: window.mac.muted == ["off"])
        window.all.stop_one(1)
        window.until(lambda: window.all.count == 2)
        assert window.mac.muted == ["off"]
        window.all.stop_one(2)
        window.until(lambda: window.all.count == 1)
        assert window.mac.muted == ["off", "on"]
        window.end()
        assert window.mac.muted == ["off", "on"]

    def test_the_order_in_the_card(self, window: Desk) -> None:
        """Checks: two that wait and two that record, made in another order.
        Expected: recording first by the stop, then waiting by the start.
        """
        window.add(PLAYER, start="22:30", end="23:30")
        window.add(BRAVE, start="22:00", end="22:20")
        window.add(CHROME, end="22:50")
        window.add(SAFARI, end="21:50")
        window.until(lambda: window.recording() == {1, 2})
        window.until(lambda: list(window.statuses().values()).count(Status.RECORDING) == 2)
        assert [entry.number for entry in window.all.entries()] == [4, 3, 2, 1]
        window.end()

    def test_the_log_has_the_number(self, window: Desk) -> None:
        """Checks: the lines of two reservations.
        Expected: each has its number, and its level, its kind and its path are still found.
        """
        window.add(SAFARI)
        window.add(CHROME)
        window.until(lambda: window.recording() == {1, 2})
        window.end()
        saved = [line for line in window.lines if "SAVED" in line]
        assert {line.split("] ")[1].split(" ")[0] for line in saved} == {"#1", "#2"}
        assert all((split_link(line) or ("", "", ""))[1].endswith(".mp4") for line in saved)
        assert line_level("[2026-12-28 21:00:00] #2 WARN something") == "warn"
        assert line_source("[2026-12-28 21:00:00] #2 CROP done") == "processing"

    def test_clearing_the_list(self, window: Desk) -> None:
        """Checks: the list is cleared while one is finished and one records.
        Expected: only the finished one goes.
        """
        window.add(SAFARI)
        window.add(CHROME)
        window.until(lambda: window.recording() == {1, 2})
        window.all.stop_one(1)
        window.until(lambda: window.all.count == 1)
        assert len(window.all.videos()) == 2
        window.all.clear_finished()
        assert [video.number for video in window.all.videos()] == [2]
        window.end()

    def test_status(self, window: Desk) -> None:
        """Checks: the answer to ``/status`` with one that records and one that waits.
        Expected: both with their numbers and times, and no program, as it leaves the Mac.
        """
        window.add(SAFARI, CHROME)
        window.add(BRAVE, start="22:00")
        window.until(lambda: window.recording() == {1, 2})
        window.until(lambda: window.statuses()[1] is Status.RECORDING)
        report = window.all.report()
        window.end()
        fields = dict(report.fields)
        assert report.title == "予約 2 件（録画中 1、待機 1）"
        assert "録画中" in fields["予約 1"] and "2 / 2" in fields["予約 1"]
        assert "開始待ち" in fields["予約 2"] and "22:00:00" in fields["予約 2"]
        assert not any(w.program in repr(report) for w in ALL)

    def test_notifications(self, window: Desk, monkeypatch: pytest.MonkeyPatch) -> None:
        """Checks: what is sent with one reservation, and with two.
        Expected: no number at first; later each has its number and never a program.
        """
        sent: list[Notification] = []

        class Notifier:
            """Keeps what would be sent."""

            def __init__(self, settings: object, on_error: object) -> None:
                """Take what the real one takes."""

            def send(self, notification: Notification) -> None:
                """Keep it."""
                sent.append(notification)

            def close(self, timeout: float) -> None:
                """Do nothing."""

        monkeypatch.setattr("pyrecslot.cli.app.DiscordNotifier", Notifier)
        monkeypatch.setenv(
            "PYRECSLOT_DISCORD_WEBHOOK_URL", "https://discord.com/api/webhooks/1/made-up-for-a-test"
        )
        window.add(SAFARI)
        window.until(lambda: len(sent) == 1)
        assert sent[0].title == t("notify.recording.started")
        window.add(CHROME, BRAVE)
        window.until(lambda: len(sent) == 2)
        window.end()
        started = t("notify.recording.started")
        assert sent[1].title == t("notify.reservation", name="予約 2", title=started)
        assert {note.title[:4] for note in sent[2:]} == {"予約 1", "予約 2"}
        assert not any(w.program in repr(note) for note in sent for w in ALL)


class TestRules:
    """What does not go together is refused before it starts."""

    def test_the_same_window(self, window: Desk) -> None:
        """Checks: a window that another one records at the same time, then right after it.
        Expected: refused with the number of the other; allowed when they only touch.
        """
        window.add(SAFARI, end="21:30")
        with pytest.raises(FormError, match="予約 1"):
            window.add(SAFARI, start="21:29", end="22:00")
        with pytest.raises(FormError, match=t("form.error.same_window")):
            window.add(CHROME, CHROME)
        window.add(SAFARI, start="21:30", end="22:00")
        assert window.all.count == 2
        window.end()

    def test_the_window_to_remove(self, window: Desk) -> None:
        """Checks: a window that is recorded now and a new one, chosen together.
        Expected: the error names the window that is recorded, not the new one, and says how to
            take it out; without it the reservation is accepted.
        """
        window.add(SAFARI)
        with pytest.raises(FormError) as refused:
            window.add(SAFARI, CHROME)
        assert f"Safari: {SAFARI.title}" in str(refused.value)
        assert "欄の右の" in str(refused.value)
        assert "Chrome" not in str(refused.value)
        with pytest.raises(FormError) as alone:
            window.add(SAFARI)
        assert "欄の右の" not in str(alone.value)
        window.add(CHROME)
        assert window.all.count == 2
        window.end()

    def test_the_whole_screen(self, window: Desk) -> None:
        """Checks: a window beside the whole screen, and the other way round.
        Expected: refused while they overlap, allowed later.
        """
        assert MAIN.primary
        window.add(end="21:30")
        with pytest.raises(FormError, match="予約 1"):
            window.add(SAFARI, start="21:10", end="22:00")
        window.add(SAFARI, start="21:30", end="22:00")
        with pytest.raises(FormError, match="予約 2"):
            window.add(start="21:40", end="22:10")
        assert window.all.count == 2
        window.end()

    def test_four_windows_at_once(self, window: Desk) -> None:
        """Checks: three windows until 22:00, two more from 21:30, then two from 22:00.
        Expected: the fifth window at the same time is refused with the time; later it is fine.
        """
        window.add(SAFARI, CHROME, BRAVE, end="22:00")
        with pytest.raises(FormError, match="21:30:00"):
            window.add(PLAYER, SECOND, start="21:30", end="22:30")
        window.add(PLAYER, SECOND, start="22:00", end="22:30")
        window.add(CHROME, SAFARI, start="22:00", end="22:30")
        with pytest.raises(FormError, match="22:00:00"):
            window.add(BRAVE, start="22:00", end="22:30")
        with pytest.raises(FormError):
            window.add(*ALL)
        window.end()

    def test_a_refusal_leaves_nothing(self, window: Desk) -> None:
        """Checks: a refused reservation, then a good one.
        Expected: the refused one is not running, and the number is not used up.
        """
        window.add(SAFARI)
        with pytest.raises(FormError):
            window.add(SAFARI)
        assert window.all.count == 1
        window.add(CHROME)
        assert set(window.statuses()) == {1, 2}
        window.end()

    def test_two_windows_of_a_program(self, window: Desk) -> None:
        """Checks: another window of the same program at the same time, without sound, and later.
        Expected: allowed; a note on the mixed sound only if it is recorded at the same time.
        """
        assert window.add(SAFARI, end="21:30", sound=False) == ""
        assert window.add(SECOND, start="21:30", end="22:00") == ""
        window.end()
        window.add(SAFARI, end="21:30")
        assert "Safari" in window.add(SECOND)
        window.end()


class TestSeveralWindows:
    """One reservation with several windows beside another one."""

    def test_the_videos_of_the_list(self, window: Desk) -> None:
        """Checks: two windows, of which one is closed early; then the end.
        Expected: both are listed while they record; the closed one is finished before the other,
            and the result tells that not all was recorded.
        """
        window.clock.hold("20:59:30")
        window.add(SAFARI, CHROME, end="21:01")
        window.until(lambda: window.recording() == {1, 2})
        assert [bool(video.growing) for video in window.all.videos()] == [True, True]
        window.mac.closed.add(1)
        window.until(lambda: window.all.videos()[0].outcome is Outcome.ENDED_EARLY)
        assert window.all.videos()[1].growing is not None
        window.clock.go()
        window.all.wait(PATIENCE)
        assert window.finished[0].outcome is Outcome.PARTIAL and window.finished[0].error
        first, second = window.all.videos()
        assert (first.outcome, second.outcome) == (Outcome.ENDED_EARLY, Outcome.COMPLETED)
        assert first.path.name.endswith(" 1 Safari.mp4")
        assert second.path.name.endswith(" 2 Google Chrome.mp4")

    def test_many_threads(self, window: Desk) -> None:
        """Checks: the window asks for everything all the time while four windows are recorded.
        Expected: no error, and four videos.
        """
        problems: list[Exception] = []
        done = threading.Event()

        def look() -> None:
            """Ask what the window asks four times a second."""
            while not done.is_set():
                try:
                    window.all.entries()
                    window.all.videos()
                except Exception as exc:
                    problems.append(exc)
                    return

        looking = threading.Thread(target=look)
        looking.start()
        window.clock.hold("21:00:30")
        window.add(SAFARI, CHROME, start="21:00", end="21:01")
        window.add(BRAVE, end="21:02")
        window.add(PLAYER, end="21:01")
        window.until(lambda: window.recording() == {1, 2, 3, 5})
        window.clock.go()
        window.all.wait(PATIENCE)
        done.set()
        looking.join()
        assert not problems and len(window.files) == 4
        assert window.all.entries() == []
