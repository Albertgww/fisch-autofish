"""Fisch Autofish: one small window that starts and stops the Fisch macro. Nothing else.

    pyw -3.13 fisch.py

It runs the saved macro with the MacroSight engine and never changes the macro file.
"""

from __future__ import annotations

import ctypes
import sys
import time
from pathlib import Path

from PySide6.QtCore import QLockFile, QObject, Qt, QTimer, Signal
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (QApplication, QGridLayout, QGroupBox, QLabel, QMessageBox, QPushButton,
                               QVBoxLayout, QWidget)

from macrosight.engine.hotkeys import HotkeyListener
from macrosight.engine.runner import MacroRunner
from macrosight.model import history, schema
from macrosight.model.store import MacroStore
from macrosight.paths import data_dir

MACRO_ID = "m_dfd236"  # "Fisch Autofish"
TITLE = "Fisch Autofish"
ICON = Path(__file__).with_name("fisch.ico")


class Bridge(QObject):
    """Engine and hotkey threads reach the window only through these queued signals."""

    event = Signal(object)
    start = Signal()
    stop = Signal()


class FischWindow(QWidget):
    def __init__(self, macro: dict, folder, runner_factory=MacroRunner) -> None:
        super().__init__()
        self.macro, self.folder, self.runner_factory = macro, folder, runner_factory
        self.runner = None
        self.active = False
        self.began = 0.0
        self.catches_id = next((v["id"] for v in macro.get("variables", []) if v["name"] == "Catches"), None)

        self.setWindowTitle(TITLE)
        self.setWindowFlags(Qt.WindowType.Window | Qt.WindowType.WindowTitleHint | Qt.WindowType.WindowSystemMenuHint
                            | Qt.WindowType.WindowMinimizeButtonHint | Qt.WindowType.WindowCloseButtonHint)

        self.status = QLabel("Stopped")
        self.status.setWordWrap(True)
        self.time = QLabel("0:00:00")
        self.catches = QLabel("0")
        box = QGroupBox("This run")
        info = QGridLayout(box)
        for row, (name, value) in enumerate((("Status:", self.status), ("Time:", self.time),
                                             ("Fish caught:", self.catches))):
            info.addWidget(QLabel(name), row, 0, Qt.AlignmentFlag.AlignTop)
            info.addWidget(value, row, 1, Qt.AlignmentFlag.AlignTop)
        info.setColumnStretch(1, 1)

        self.start_btn = QPushButton("Start (F6)")
        self.stop_btn = QPushButton("Stop (F8)")
        buttons = QGridLayout()
        for col, b in enumerate((self.start_btn, self.stop_btn)):
            b.setMinimumHeight(44)
            b.setFocusPolicy(Qt.FocusPolicy.NoFocus)  # a Space the macro presses must never click a button
            buttons.addWidget(b, 0, col)
        self.start_btn.clicked.connect(lambda: self.start(float(self.macro["settings"].get("start_delay", 3))))
        self.stop_btn.clicked.connect(self.stop)

        layout = QVBoxLayout(self)
        layout.addWidget(box)
        layout.addLayout(buttons)
        self.setFixedSize(340, 190)

        self.bridge = Bridge()
        self.bridge.event.connect(self.on_event)
        self.bridge.start.connect(lambda: self.start(0.0))  # the game is already in front
        self.bridge.stop.connect(self.stop)
        self.timer = QTimer(self)
        self.timer.setInterval(250)
        self.timer.timeout.connect(self.refresh)
        self.show_active(False)

    def show_active(self, on: bool) -> None:
        self.active = on
        self.start_btn.setEnabled(not on)
        self.stop_btn.setEnabled(on)

    def start(self, delay: float) -> None:
        if self.active:
            return
        self.runner = self.runner_factory(self.macro, self.folder, self.bridge.event.emit)
        self.began = time.time() + delay
        self.status.setText("Running")
        self.show_active(True)
        self.runner.start(delay=delay)
        self.refresh()
        self.timer.start()

    def stop(self) -> None:
        if self.active:
            self.runner.stop()

    def refresh(self) -> None:
        s = int(max(0.0, time.time() - self.began))
        self.time.setText(f"{s // 3600}:{s // 60 % 60:02}:{s % 60:02}")
        if self.catches_id:
            self.catches.setText(f"{self.runner.vars.get(self.catches_id):.0f}")

    def on_event(self, e) -> None:
        if e.kind == "status":
            state = e.data["state"]
            if state in ("countdown", "error", "recovering"):
                self.status.setText(e.data["text"])
            elif state == "running":
                self.status.setText("Running")
        elif e.kind == "log" and e.data.get("level") == "warn":
            self.status.setText(e.data["text"])
        elif e.kind == "finished":
            self.timer.stop()
            self.refresh()
            reason = e.data.get("reason", "done")
            if reason != "error":  # an error stays readable
                self.status.setText("Stopped")
            history.add_run(self.macro["id"], self.macro["name"], self.began, time.time() - self.began, reason)
            self.show_active(False)

    def closeEvent(self, event) -> None:
        if self.active:
            self.runner.stop()
            self.runner.join(6.0)  # lets the last Discord message go out (or be deleted)
        super().closeEvent(event)


def main() -> int:
    # its own taskbar button, with our icon instead of Python's
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("MacroSight.Fisch")
    app = QApplication(sys.argv)
    app.setApplicationName(TITLE)
    app.setStyle("windowsvista")  # the plain Windows look
    app.setWindowIcon(QIcon(str(ICON)))
    lock = QLockFile(str(data_dir() / "fisch.lock"))
    lock.setStaleLockTime(0)
    if not lock.tryLock(100):  # two windows would both answer F6
        QMessageBox.information(None, TITLE, "Fisch Autofish is already open.")
        return 1
    store = MacroStore()
    try:
        macro = store.load(MACRO_ID)
    except (OSError, ValueError) as e:
        QMessageBox.critical(None, TITLE, f"The Fisch macro couldn't be opened.\n\n{e}")
        return 1
    errors = [p for p in schema.validate(macro) if p.level == "error"]
    if errors:
        QMessageBox.critical(None, TITLE, f"The Fisch macro has {len(errors)} problem(s):\n\n{errors[0]}")
        return 1
    win = FischWindow(macro, store.folder(MACRO_ID))
    hotkeys = HotkeyListener({"F6": win.bridge.start.emit, "F8": win.bridge.stop.emit})
    hotkeys.start()
    win.show()
    code = app.exec()
    hotkeys.stop()
    return code


if __name__ == "__main__":
    sys.exit(main())
