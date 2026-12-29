from tkinter import TclError
from unittest.mock import Mock

import FreeSimpleGUI
import pytest

from gui.simpleGUI import MainInterface


@pytest.fixture
def window(monkeypatch):
    window = Mock()
    monkeypatch.setattr(FreeSimpleGUI, "Window", Mock(return_value=window))
    return window


@pytest.mark.parametrize("message", [
    "no display name and no $DISPLAY environment variable",
    'couldn\'t connect to display ":0"',
])
def test_no_display_exits_with_a_helpful_message(window, message):
    window.read.side_effect = TclError(message)

    with pytest.raises(SystemExit, match="graphical display"):
        MainInterface().createLayout()

    window.minimize.assert_not_called()


def test_unrelated_tk_errors_are_not_hidden(window):
    window.read.side_effect = TclError("unknown color name")

    with pytest.raises(TclError, match="unknown color name"):
        MainInterface().createLayout()


def test_working_window_still_starts_minimized(window, monkeypatch):
    monkeypatch.delenv("DISPLAY", raising=False)
    window.read.return_value = (None, {})

    MainInterface().createLayout()

    window.minimize.assert_called_once_with()
