"""Follow the native light/dark signal after applying Plasma's startup hint."""
import os

import gi
gi.require_version("Adw", "1")
gi.require_version("Gtk", "4.0")
from gi.repository import Adw, Gtk


def follow_desktop():
    """Initialize after Adw.init(). Only an explicit boolean crosses execve."""
    manager = Adw.StyleManager.get_default()
    settings = Gtk.Settings.get_default()
    light, dark = Adw.ColorScheme.FORCE_LIGHT, Adw.ColorScheme.FORCE_DARK
    native = {Gtk.InterfaceColorScheme.DARK: dark, Gtk.InterfaceColorScheme.LIGHT: light}
    # GTK's isolated settings backend can report light even on a dark desktop.
    hint = {"1": dark, "0": light}.get(os.environ.get("PERSONAFORGE_DARK"))

    def apply(source, *_):
        scheme = native.get(source.props.gtk_interface_color_scheme, Adw.ColorScheme.DEFAULT)
        if manager.get_color_scheme() != scheme:
            manager.set_color_scheme(scheme)

    if hint is None:
        apply(settings)
    else:
        manager.set_color_scheme(hint)
    settings.connect("notify::gtk-interface-color-scheme", apply)
