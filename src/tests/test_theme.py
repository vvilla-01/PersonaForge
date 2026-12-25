"""Use synthetic GTK/KDE preferences, never the build user's settings."""
from pathlib import Path
import os
import subprocess
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from personaforge import theme


class DesktopThemeTests(unittest.TestCase):
    def test_native_changes_and_fallback(self):
        gtk = theme.Gtk.InterfaceColorScheme
        adw = theme.Adw.ColorScheme
        for hint, expected in (("1", adw.FORCE_DARK), ("0", adw.FORCE_LIGHT),
                               ("theme.css", adw.DEFAULT)):
            with self.subTest(hint=hint):
                # Adw reports light with the isolated in-memory backend.
                initial = gtk.LIGHT if hint == "1" else gtk.UNSUPPORTED
                settings = Mock(props=SimpleNamespace(gtk_interface_color_scheme=initial))
                manager = Mock()
                with patch.object(theme.Gtk.Settings, "get_default", return_value=settings), \
                     patch.object(theme.Adw.StyleManager, "get_default", return_value=manager), \
                     patch.dict(os.environ, PERSONAFORGE_DARK=hint):
                    theme.follow_desktop()
                manager.set_color_scheme.assert_called_with(expected)
                signal, callback = settings.connect.call_args.args
                self.assertEqual(signal, "notify::gtk-interface-color-scheme")
                for scheme, result in ((gtk.DARK, adw.FORCE_DARK), (gtk.LIGHT, adw.FORCE_LIGHT),
                                       (gtk.DEFAULT, adw.DEFAULT)):
                    settings.props.gtk_interface_color_scheme = scheme
                    callback(settings, None)
                    manager.set_color_scheme.assert_called_with(result)


class PlasmaReaderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.binary = Path(temp.name) / "probe"
        source = """
#define main plasma_main
#include "plasma.c"
#undef main
int main(void) {
    int home = open(".", O_PATH | O_DIRECTORY);
    int hint = preference(home);
    close(home);
    puts(hint == DARK ? "dark" : hint == LIGHT ? "light" : "unknown");
    return 0;
}
"""
        subprocess.run(["gcc", "-I", str(Path(__file__).resolve().parents[1]),
                        "-Werror", "-Wall", "-Wextra", "-x", "c", "-", "-lselinux", "-o", cls.binary],
                       input=source, text=True, check=True)

    def setUp(self):
        home = self.enterContext(tempfile.TemporaryDirectory())
        self.root = Path(home)
        self.settings = self.root / ".config/gtk-4.0/settings.ini"
        self.settings.parent.mkdir(parents=True)
        self.kde = self.root / ".config/kdeglobals"

    def read_hint(self):
        return subprocess.check_output([self.binary], cwd=self.root, text=True, timeout=3).strip()

    def test_gtk_overrides_kde(self):
        self.assertEqual(self.read_hint(), "unknown")
        self.kde.write_text("[Colors:Window]\nBackgroundNormal=32,35,38\n")
        self.assertEqual(self.read_hint(), "dark")
        self.settings.write_text("[Settings]\ngtk-application-prefer-dark-theme=false\n")
        self.assertEqual(self.read_hint(), "light")
        self.kde.write_text("[Colors:Window]\nBackgroundNormal=242,244,249\n")
        self.settings.write_text("[Settings]\ngtk-application-prefer-dark-theme=true\n")
        self.assertEqual(self.read_hint(), "dark")
        self.settings.write_text("[Other]\ngtk-application-prefer-dark-theme=true\n")
        self.assertEqual(self.read_hint(), "light")
        self.kde.write_text("[Colors:Window]\nBackgroundNormal=0,0,500\n")
        self.assertEqual(self.read_hint(), "unknown")

    def test_unsafe_inputs_are_ignored(self):
        valid = "[Settings]\ngtk-application-prefer-dark-theme=true\n"
        for text in (valid + "\0", valid + ("#" * 16385), valid.strip() + " extra"):
            self.settings.write_text(text)
            self.assertEqual(self.read_hint(), "unknown")
        self.settings.write_text(valid)
        self.settings.chmod(0o666)
        self.assertEqual(self.read_hint(), "unknown")
        self.settings.unlink()
        os.mkfifo(self.settings)
        self.assertEqual(self.read_hint(), "unknown")
        self.settings.unlink()
        target = self.root / "other"
        target.write_text(valid)
        self.settings.symlink_to(target)
        self.assertEqual(self.read_hint(), "unknown")
        self.settings.unlink()
        self.settings.hardlink_to(target)
        self.assertEqual(self.read_hint(), "unknown")
        self.settings.unlink()
        self.settings.parent.rmdir()
        self.settings.parent.symlink_to(self.root, target_is_directory=True)
        (self.root / "settings.ini").write_text(valid)
        self.assertEqual(self.read_hint(), "unknown")
