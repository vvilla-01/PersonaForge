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
            "--shell=kiosk-shell.so", "--socket=wayland-21", "--idle-time=0", "--height=800",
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
        self.assertIsNone(self.window.active_dialog)
        # Identity uses slots without a weakref slot. Count tagged objects only.
        marker = self.id()
        retained = sum(isinstance(obj, Identity) and obj.service == marker
                       for obj in gc.get_objects())
        self.assertEqual(retained, 0, "A plaintext account is still referenced")

    def test_fixed_size_on_profile_and_history(self):
        self.assertFalse(self.window.get_resizable())
        self.assertEqual((self.window.get_width(), self.window.get_height()), (568, 652))
        self.saved()
        self.window._history()
        self.settle()
        self.assertFalse(self.window.get_resizable())
        self.assertEqual((self.window.get_width(), self.window.get_height()), (568, 652))
        self.window._lock()

    def test_window_follows_color_changes(self):
        manager = app.Adw.StyleManager.get_default()
        original = manager.get_color_scheme()
        self.addCleanup(manager.set_color_scheme, original)
        for scheme in (app.Adw.ColorScheme.FORCE_DARK, app.Adw.ColorScheme.FORCE_LIGHT):
            manager.set_color_scheme(scheme)
            self.settle()
            self.assertEqual(self.window.has_css_class("pf-dark"),
                             scheme == app.Adw.ColorScheme.FORCE_DARK)

    def test_profile_display_and_copy(self):
        w = self.window
        item = w.current
        self.assertIn(item.gender, w.birthday.get_text())
        self.assertEqual(w.pronouns.get_label(), item.pronouns)
        self.assertEqual(w.full_name.get_text(), item.full_name)
        self.assertEqual([k.get_text() for k, _ in w.fields],
                         ["Lives in", "Born in", "Profession", "Education", "Hobbies", "Interests"])
        self.assertEqual([v.get_text() for _, v in w.fields],
                         [item.residence, item.birthplace, item.profession, item.education,
                          ", ".join(item.hobbies),
                          ", ".join(item.interests)])
        w.service.set_text("Example")
        with patch.object(w.clip, "copy", return_value=True) as copied:
            w._copy("Identity")
            copied.assert_called_once_with(app.replace(item, service="Example").summary())
            self.assertNotIn(item.password, copied.call_args.args[0])
            w._copy("Password")
            self.assertEqual(copied.call_args.args[0], item.password)
        legacy = Identity("", item.first, item.middle, item.last, item.birthday,
                          item.username, item.password)
        w._show(legacy)
        self.assertFalse(w.details.get_visible())
        self.assertFalse(w.pronouns.get_visible())
        self.assertFalse(w.saved_pronouns.get_visible())
        self.assertTrue(all(not v.get_text() for _, v in w.fields))
        w._show(app.replace(item, profession="", education="", prefix="", suffix=""))
        self.assertEqual([k.get_text() for k, _ in w.fields if k.get_visible()],
                         ["Lives in", "Born in", "Hobbies", "Interests"])

    def test_long_career_fields_wrap_and_copy_in_the_fixed_window(self):
        w = self.window
        item = app.replace(w.current, service="Books", profession="Mental health counselor",
                           education="Master’s degree in clinical mental health counseling")
        w._show(item)
        self.settle()
        self.assertEqual((w.get_width(), w.get_height()), (568, 652))
        with patch.object(w.clip, "copy", return_value=True) as copied:
            w._copy("Identity")
            labels = (item.profession, item.education)
            for (_, field), label in zip(w.fields[2:4], labels, strict=True):
                self.assertEqual(field.get_text(), label)
                self.assertTrue(field.get_wrap())
                self.assertFalse(field.get_layout().is_ellipsized())
                self.assertIn(label, copied.call_args.args[0])

    def test_long_pastimes_wrap_and_copy_in_the_fixed_window(self):
        w = self.window
        item = app.replace(w.current, service="Books",
                           hobbies=("Miniature painting", "Wildlife tracking", "Community theater"),
                           interests=("Mechanical design", "Native species", "Live shows"))
        w._show(item)
        self.settle()
        self.assertEqual((w.get_width(), w.get_height()), (568, 652))
        with patch.object(w.clip, "copy", return_value=True) as copied:
            w._copy("Identity")
            for (_, field), labels in zip(w.fields[-2:], (item.hobbies, item.interests), strict=True):
                self.assertEqual(field.get_text(), ", ".join(labels))
                self.assertTrue(field.get_wrap())
                self.assertFalse(field.get_layout().is_ellipsized())
                self.assertIn(field.get_text(), copied.call_args.args[0])

    def test_postal_codes_stay_visible_after_refresh_and_copy(self):
        w = self.window
        item = app.replace(w.current, service="Books", username="page_reader02116",
                           city="Boston", state="Massachusetts", residence_zip="02116",
                           birth_city="Seattle", birth_state="Washington",
                           birth_country="United States", birth_zip="98103")
        w._show(item)
        expected = ["Boston, Massachusetts 02116", "Seattle, Washington 98103, United States"]
        self.assertEqual([v.get_text() for _, v in w.fields[:2]], expected)
        with patch.object(app, "new_username", return_value="page_reader98103"):
            w._refresh("username")
        self.assertEqual(w.current, app.replace(item, username="page_reader98103"))
        self.assertEqual([v.get_text() for _, v in w.fields[:2]], expected)
        with patch.object(w.clip, "copy", return_value=True) as copied:
            w._copy("Identity")
            for value in [*expected, w.current.username]:
                self.assertIn(value, copied.call_args.args[0])
            self.assertNotIn(item.password, copied.call_args.args[0])
        w._show(app.replace(item, residence_zip="", birth_zip=""))
        self.assertEqual([v.get_text() for _, v in w.fields[:2]],
                         ["Boston, Massachusetts", "Seattle, Washington, United States"])

    def test_full_birth_postcodes_survive_refresh_and_identity_copy(self):
        w = self.window
        for city, region, country, code, mixed in (
                ("Toronto", "Ontario", "Canada", "M5V 2T6", "m5V2t6"),
                ("London", "England", "United Kingdom", "WC1H 9AA", "wC1h9Aa")):
            item = app.replace(w.current, service="Books", birth_city=city, birth_state=region,
                               birth_country=country, birth_zip=code, username="zoe.draws1984")
            w._show(item)
            compact = code.replace(" ", "")
            with (patch("personaforge.handles._words", return_value=("anna", "reads")),
                  patch("personaforge.handles.secrets.randbelow", side_effect=(78, 74, 1, 1)),
                  patch("personaforge.handles.secrets.randbits", side_effect=(1, 0, 1, 0, 1)),
                  patch("personaforge.handles.secrets.choice",
                        side_effect=lambda values: compact if compact in values else values[0])):
                w._refresh("username")
            self.assertEqual(w.username.get_text(), "annareads" + mixed)
            expected = f"{city}, {region} {code}, {country}"
            self.assertEqual(w.fields[1][1].get_text(), expected)
            self.assertEqual(w.current.birth_zip, code)
            with patch.object(w.clip, "copy", return_value=True) as copied:
                w._copy("Identity")
                self.assertIn(expected, copied.call_args.args[0])
                self.assertIn("annareads" + mixed, copied.call_args.args[0])
                self.assertNotIn(item.password, copied.call_args.args[0])

    def test_draft_name_menu(self):
        w = self.window
        before = app.replace(w.current, gender="Woman", profession="Pediatrician",
                             education="Doctor of Medicine (M.D.)", prefix="Dr.", suffix="",
                             birthday=app.date(app.date.today().year - 45, 1, 1))
        w._show(before)
        w.service.set_text("Books")
        popover = w.name_menu.get_popover()
        if not w.get_display().get_default_seat():
            popover.set_autohide(False)
        w.name_menu.popup()
        self.settle()
        self.assertTrue(popover.get_visible())
        toggles = [b for b in children(popover) if isinstance(b, app.Gtk.ToggleButton)]
        self.assertEqual([b.get_label() for b in toggles],
                         ["None", "Dr.", "Ms.", "Mrs.", "None", *app.SUFFIXES])
        self.assertEqual([b.get_label() for b in toggles if b.get_active()], ["Dr.", "None"])
        w._reveal()
        with patch.object(w.clip, "clear", return_value=True) as clear:
            toggles[2].emit("clicked")
            clear.assert_called_once()
        self.assertFalse(w.reveal_until)
        next(b for b in toggles if b.get_label() == "Sr.").emit("clicked")
        self.assertEqual(w.current, app.replace(before, prefix="Ms.", suffix="Sr."))
        self.assertEqual(w.full_name.get_text(), w.current.full_name)
        self.assertEqual(w.full_name.get_tooltip_text(), w.current.full_name)
        self.assertEqual(w._item().service, "Books")
        self.assertIn(w.current.full_name, w._item().summary())
        toggles[0].emit("clicked")
        toggles[4].emit("clicked")
        self.assertEqual(w.current, app.replace(before, prefix="", suffix=""))
        self.assertEqual(w.service.get_text(), "Books")

    def test_title_edit_only_affects_the_next_username_draw(self):
        w = self.window
        before = app.replace(w.current, first="Morgan", middle="Anne", last="Stone",
                             prefix="Ms.", suffix="", gender="Woman", pronouns="she/her",
                             username="ms_morgan1984", profession="Barista",
                             education="High school diploma")
        w._show(before)
        popover = w.name_menu.get_popover()
        button = next(b for b in children(popover) if isinstance(b, app.Gtk.ToggleButton)
                      and b.get_label() == "Mrs.")
        button.emit("clicked")
        w._set_pronouns("she/they")
        edited = app.replace(before, prefix="Mrs.", pronouns="she/they")
        self.assertEqual(w.current, edited)
        self.assertEqual(w.username.get_text(), before.username)
        with (patch("personaforge.handles.secrets.randbelow", side_effect=(116,)),
              patch("personaforge.handles.secrets.choice", side_effect=lambda seq: seq[0])):
            w._refresh("username")
        self.assertEqual(w.current, app.replace(edited, username="mrs_morganstone"))
        self.assertEqual(w.username.get_text(), w.current.username)

    def test_name_menu_eligibility_and_read_only_records(self):
        w = self.window
        before = app.replace(w.current, gender="Man", prefix="Mr.", suffix="",
                             profession="Attorney", education="Juris Doctor (J.D.)",
                             birthday=app.date(app.date.today().year - 44, 1, 1))
        w._show(before)
        toggles = [b for b in children(w.name_menu.get_popover())
                   if isinstance(b, app.Gtk.ToggleButton)]
        self.assertEqual([b.get_label() for b in toggles],
                         ["None", "Mr.", "None", "Jr.", "II", "III", "IV"])
        w._set_name_part(toggles[1], "prefix", "Dr.")
        w._set_name_part(toggles[1], "suffix", "Sr.")
        self.assertEqual(w.current, before)
        with patch.object(w, "busy", True):
            toggles[0].emit("clicked")
            self.assertEqual(w.current, before)
        self.saved()
        self.assertFalse(w.name_menu.get_visible())
        self.assertIsNone(w.name_menu.get_popover().get_child())
        saved = w.current
        w._set_name_part(toggles[0], "prefix", "")
        self.assertEqual(w.current, saved)
        del saved
        w._lock()
        self.assertTrue(w.name_menu.get_visible())
        self.assert_released()

    def test_draft_pronoun_picker_and_saved_read_only(self):
        w = self.window
        w.service.set_text("Books")
        before = w.current
        # A headless compositor has no pointer seat for an autohide grab.
        if not w.get_display().get_default_seat():
            w.pronouns.get_popover().set_autohide(False)
        w.pronouns.popup()
        self.settle()
        self.assertTrue(w.pronouns.get_popover().get_visible())
        w.pronouns.get_popover().get_child().get_child_at(1, 0).emit("clicked")
        for choice in app.PRONOUNS:
            w._set_pronouns(choice)
            self.assertEqual(w.current, app.replace(before, pronouns=choice))
            self.assertEqual(w.pronouns.get_label(), choice)
            self.assertEqual(w.service.get_text(), "Books")
            self.assertIn("Pronouns — " + choice, w._item().summary())
        self.saved()
        saved = w.current
        self.assertFalse(w.pronouns.get_visible())
        self.assertEqual(w.saved_pronouns.get_text(), saved.pronouns)
        w._set_pronouns("it/its")
        self.assertEqual(w.current, saved)
        w._lock()

    def test_refresh_only_unsaved_credentials(self):
        w = self.window
        w.service.set_text("Example")
        original = w.current
        w._reveal()
        w.refresh_user.emit("clicked")
        self.assertNotEqual(w.current.username, original.username)
        self.assertEqual(app.replace(w.current, username=original.username), original)
        self.assertFalse(w.reveal_until)
        new_user = w.current
        w.refresh_password.emit("clicked")
        self.assertNotEqual(w.current.password, original.password)
        self.assertEqual(app.replace(w.current, password=original.password), new_user)
        self.assertEqual(w.service.get_text(), "Example")
        self.saved()
        saved = w.current
        for button in (w.refresh_user, w.refresh_password):
            self.assertFalse(button.get_visible())
            button.emit("clicked")
            self.assertEqual(w.current, saved)
        w._lock()

    def test_lock_saved_identity(self):
        self.saved()
        self.window._reveal()
        self.window._lock()
        self.assertFalse(self.window.reveal_until)
        self.assertEqual(self.window.service.get_text(), "")
        self.assert_released()

    def test_timeout_closes_delete_dialog(self):
        self.saved()
        self.window._history()
        self.window._remove(self.window.current)
        self.settle()
        self.assertTrue(self.window.active_dialog.get_mapped())
        self.window.last_active = app.clock() - app.LOCK_SECONDS - 1
        self.window._tick()
        self.assert_released()

    def test_cancel_delete(self):
        self.saved()
        self.window._history()
        self.window._remove(self.window.current)
        self.settle()
        self.window.active_dialog.force_close()
        self.settle()
        self.window._lock()
        self.assert_released()

    def test_cancel_export(self):
        self.saved()
        self.window._export()
        self.settle()
        self.window.active_dialog.force_close()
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
        self.window.active_dialog.force_close()
        self.settle()
        self.window._show(app.generate())
        self.assert_released()

    def passphrase_fields(self):
        dialog = self.window.active_dialog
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
        self.assertIsNone(self.window.active_dialog)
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
        dialog_window = self.window.active_dialog.get_root()
        self.assertFalse(dialog_window.get_resizable())
        dialog_window.notify("is-active")
        self.settle()
        self.assertTrue(all(not f.get_delegate().get_visibility() for f in fields))
        self.window.active_dialog.force_close()

    def test_closed_passphrase_dialog(self):
        self.window._history()
        self.settle()
        fields = self.passphrase_fields()
        active = self.window.active_dialog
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
        css = app.Gtk.CssProvider()
        css.load_from_path(str(Path(app.__file__).with_name("style.css")))
        app.Gtk.StyleContext.add_provider_for_display(app.Gdk.Display.get_default(), css,
                                                      app.Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
        app.Gtk.Settings.get_default().set_property("gtk-enable-animations", False)
        result = unittest.main(verbosity=2, exit=False, warnings="default").result
        sys.exit(0 if result.wasSuccessful() else 1)
