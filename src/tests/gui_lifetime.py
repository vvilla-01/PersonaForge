"""Run with python3 -I -B tests/gui_lifetime.py and Weston installed.

Only synthetic accounts and a private headless display are used. These checks
cover live application references, not erasure of freed memory.
"""
from contextlib import contextmanager
import gc
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch
import weakref


@contextmanager
def isolated_display():
    # Initialize GTK only after discarding all inherited display and bus settings.
    with tempfile.TemporaryDirectory(prefix="pf-ui-") as home:
        os.environ.clear()
        os.environ.update(
            PATH="/usr/bin", LANG="C.UTF-8", HOME=home, XDG_RUNTIME_DIR=home,
            WAYLAND_DISPLAY="wayland-21", GDK_BACKEND="wayland", GSK_RENDERER="cairo",
            GTK_A11Y="none", GSETTINGS_BACKEND="memory", DBUS_SESSION_BUS_ADDRESS="disabled:",
        )
        with subprocess.Popen([
            "/usr/bin/weston", "--no-config", "--backend=headless", "--renderer=pixman",
            "--shell=kiosk-shell.so", "--socket=wayland-21", "--idle-time=0",
            "--log=" + home + "/weston.log",
        ], cwd=home) as server:
            try:
                for _ in range(100):
                    if server.poll() is not None:
                        raise RuntimeError("Private Weston stopped before GTK startup")
                    if (Path(home) / "wayland-21").is_socket():
                        break
                    time.sleep(.05)
                else:
                    raise RuntimeError("Private Wayland socket unavailable")
                yield
            finally:
                server.terminate()


def children(widget):
    yield widget
    child = widget.get_first_child()
    while child:
        yield from children(child)
        child = child.get_next_sibling()


class LifetimeTests(unittest.TestCase):
    def settle(self):
        # Drain pending closing and widget-disposal events before measuring.
        context = app.GLib.MainContext.default()
        deadline = time.monotonic() + 0.1
        while time.monotonic() < deadline:
            if not context.iteration(False):
                time.sleep(.005)
        gc.collect()

    def setUp(self):
        self.loop = app.GLib.MainLoop()
        self.window = app.Window(self.loop)
        self.window.present()
        self.settle()
        self.assertTrue(self.window.get_mapped())
        self.addCleanup(self.window.close)

    def saved(self):
        item = app.generate(self.id())
        self.window.vault = app.Vault(b"fixture", "test passphrase", [item])
        self.window._show(item)

    def assert_released(self):
        self.settle()
        self.assertIsNone(self.window.vault)
        self.assertIsNone(self.window.get_visible_dialog())
        # Identity uses slots without a weakref slot. Count tagged objects only.
        marker = self.id()
        retained = sum(isinstance(obj, Identity) and obj.service == marker
                       for obj in gc.get_objects())
        self.assertEqual(retained, 0, "A plaintext account is still referenced")

    def test_lock_saved_identity(self):
        self.saved()
        self.window._reveal()
        self.window._lock()
        self.assertFalse(self.window.reveal_until)
        self.assertEqual(self.window.service.get_text(), "")
        self.assert_released()

    def test_cancel_delete(self):
        self.saved()
        self.window._history()
        self.window._remove(self.window.current)
        self.settle()
        self.window.get_visible_dialog().force_close()
        self.settle()
        self.window._lock()
        self.assert_released()

    def test_cancel_export(self):
        self.saved()
        self.window._export()
        self.settle()
        self.window.get_visible_dialog().force_close()
        self.settle()
        self.window._lock()
        self.assert_released()

    def test_accept_export(self):
        self.saved()
        with patch.object(self.window, "_work") as worker:
            self.window._export()
            self.settle()
            fields = self.passphrase_fields()
            fields[-1].emit("activate")
            worker.assert_called_once()
            self.settle()
            self.assertTrue(all(not f.get_text() for f in fields))
        del worker, fields
        self.window._lock()
        self.assert_released()

    def test_cancel_save(self):
        self.window._show(app.generate(self.id()))
        self.window._save()
        self.settle()
        self.window.get_visible_dialog().force_close()
        self.settle()
        self.window._show(app.generate())
        self.assert_released()

    def passphrase_fields(self):
        dialog = self.window.get_visible_dialog()
        fields = [w for w in children(dialog) if isinstance(w, app.Gtk.PasswordEntry)]
        self.assertTrue(fields)
        for field in fields:
            field.set_text("synthetic passphrase")
        return fields

    def test_prompt_idle_timeout(self):
        self.window._history()
        self.settle()
        fields = self.passphrase_fields()
        self.window.last_active = app.clock() - app.LOCK_SECONDS - 1
        self.window._tick()
        self.settle()
        self.assertIsNone(self.window.get_visible_dialog())
        self.assertTrue(all(not f.get_text() for f in fields))

    def test_prompt_focus_change(self):
        self.window._history()
        self.settle()
        fields = self.passphrase_fields()
        for field in fields:
            text = field.get_delegate()
            self.assertIsInstance(text, app.Gtk.Text)
            text.set_visibility(True)
            self.assertTrue(text.get_visibility())
        self.window.notify("is-active")
        self.settle()
        self.assertTrue(all(not f.get_delegate().get_visibility() for f in fields))
        self.window.get_visible_dialog().force_close()

    def test_closed_passphrase_dialog(self):
        self.window._history()
        self.settle()
        fields = self.passphrase_fields()
        active = self.window.get_visible_dialog()
        dialog = weakref.ref(active)
        active.force_close()
        del active
        self.settle()
        self.assertTrue(all(not f.get_text() for f in fields))
        entries = [weakref.ref(f) for f in fields]
        del fields
        self.settle()
        self.assertIsNone(dialog(), "Closed dialog remains reachable")
        self.assertTrue(all(entry() is None for entry in entries))


if __name__ == "__main__":
    with isolated_display():
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from personaforge import app
        from personaforge.identity import Identity
        app.Adw.init()
        app.Gtk.Settings.get_default().set_property("gtk-enable-animations", False)
        result = unittest.main(verbosity=2, exit=False, warnings="default").result
        sys.exit(0 if result.wasSuccessful() else 1)
