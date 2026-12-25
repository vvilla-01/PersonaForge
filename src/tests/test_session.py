"""Simulate delayed GTK events and failed writes with no display or live data."""
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from personaforge.app import Window, LOCK_SECONDS
from personaforge.vault import Vault


class DeadlineTests(unittest.TestCase):
    def setUp(self):
        self.window = w = SimpleNamespace(
            _lock=Mock(), _hide_password=Mock(), _message=Mock(), clip=Mock(),
            pages=Mock(), set_cursor_from_name=Mock(), set_cursor=Mock(),
        )
        w.clip.expires = 0
        w.reveal_until = 0
        w.busy = False
        w.last_active = 20
        w._expire = lambda now: Window._expire(w, now)
        w.prompt = None
        w.active_dialog = None
        w.vault = Vault(b"fixture", "temporary", [])
        self.deadline = 20 + LOCK_SECONDS

    def test_expired_input_cannot_extend_unlocked_session(self):
        with patch("personaforge.app.clock", return_value=self.deadline):
            self.assertTrue(Window._activity(self.window, None))
        self.window._lock.assert_called_once()
        self.assertEqual(self.window.last_active, 20)

    def test_active_session_can_be_extended(self):
        with patch("personaforge.app.clock", return_value=self.deadline - 1):
            self.assertFalse(Window._activity(self.window, None))
        self.assertEqual(self.window.last_active, self.deadline - 1)
        self.window._lock.assert_not_called()

    def test_focus_checks_suspended_time(self):
        with patch("personaforge.app.clock", return_value=self.deadline + 3600):
            Window._focus_changed(self.window)
        self.window._hide_password.assert_called_once()
        self.window._lock.assert_called_once()

    def test_idle_prompt_without_history(self):
        self.window.vault = None
        self.window.prompt = object()
        self.assertTrue(self.window._expire(self.deadline))
        self.window._lock.assert_called_once()

    def test_suspended_operation_hidden_and_result_locked(self):
        w = self.window
        result = Vault(b"fixture", "temporary", [])
        done = Mock()
        queued = []
        with patch("personaforge.app.GLib.idle_add", side_effect=lambda *a: queued.append(a)), \
             patch("personaforge.app.threading.Thread") as thread, \
             patch("personaforge.app.clock", return_value=self.deadline + 1):
            Window._work(w, lambda: result, done)
            self.assertTrue(Window._activity(w, None))
            w.pages.set_opacity.assert_called_once_with(0)
            thread.call_args.kwargs["target"]()
            finish, *args = queued.pop()
            finish(*args)
        done.assert_not_called()
        self.assertTrue(result.closed)
        w._lock.assert_called_once()
        w.pages.set_opacity.assert_called_with(1)
