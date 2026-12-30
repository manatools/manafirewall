"""Tests for the manafirewall full-screen startup option."""

import os
from pathlib import Path
import runpy
import sys
from types import ModuleType, SimpleNamespace

import pytest

import manafirewall
from manatools.aui.yui import YUI


@pytest.mark.parametrize("backend", ["gtk", "qt", "ncurses"])
@pytest.mark.parametrize("full_screen", [False, True])
def test_launcher_applies_full_screen_before_dialog(monkeypatch, backend, full_screen):
    calls = []
    dialog_module = ModuleType("manafirewall.dialog")
    version_module = ModuleType("manafirewall.version")
    version_module.__version__ = "test"
    version_module.__project_name__ = "manafirewall"

    class Dialog:
        def __init__(self):
            calls.append(("dialog", os.environ.get("MUI_BACKEND")))

        def run(self):
            calls.append(("run", None))

    dialog_module.ManaWallDialog = Dialog
    monkeypatch.setitem(sys.modules, "manafirewall.dialog", dialog_module)
    monkeypatch.setitem(sys.modules, "manafirewall.version", version_module)
    monkeypatch.setattr(manafirewall, "dialog", dialog_module, raising=False)
    monkeypatch.setattr(
        YUI, "application",
        lambda: SimpleNamespace(
            setFullScreen=lambda enabled: calls.append(
                ("fullscreen", enabled, os.environ.get("MUI_BACKEND"))
            )
        ),
    )
    arguments = ["manafirewall", f"--{backend}"]
    if full_screen:
        arguments.append("--full-screen")
    monkeypatch.setattr(sys, "argv", arguments)
    monkeypatch.delenv("MUI_BACKEND", raising=False)

    runpy.run_path(
        str(Path(__file__).resolve().parents[1] / "scripts" / "manafirewall"),
        run_name="__main__",
    )

    expected = [("fullscreen", True, backend)] if full_screen else []
    assert calls == expected + [("dialog", backend), ("run", None)]
