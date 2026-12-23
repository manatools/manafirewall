"""Tests for manafirewall About runtime metadata."""

import manafirewall.runtime as runtime_module


def test_runtime_about_information_includes_framework_and_backend(monkeypatch):
    monkeypatch.setattr(
        runtime_module, "python_manatools_version", lambda: "0.99.6")
    monkeypatch.setattr(
        runtime_module.MUI.YUI,
        "backend_name",
        lambda: "ncurses",
        raising=False,
    )

    information = runtime_module.runtime_about_information()

    assert "<b>python-manatools:</b> 0.99.6" in information
    assert "<b>User interface backend:</b> ncurses" in information
