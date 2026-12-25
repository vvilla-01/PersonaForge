"""Native Wayland UI. Started only by the confined launcher."""
from collections.abc import Callable
from dataclasses import dataclass, replace
from datetime import date
from pathlib import Path
import threading
import time

import cairo
import gi
gi.require_version("Gtk", "4.0")
gi.require_version("Gdk", "4.0")
gi.require_version("Adw", "1")
gi.require_version("Graphene", "1.0")
gi.require_foreign("cairo")
from gi.repository import Adw, Gdk, GLib, Graphene, Gtk, Pango

from .careers import SUFFIXES, prefixes
from .identity import clean_service, generate, new_password, new_username
from .profiles import PRONOUNS, age_on
from .theme import follow_desktop
from .vault import Vault, VaultError, export_entry

VERTICAL = Gtk.Orientation.VERTICAL
CENTER = Gtk.Align.CENTER
LOCK_SECONDS = 300
CLIPBOARD_SECONDS = 30
REVEAL_SECONDS = 15


def clock():
    # Include suspended time so an unlocked session expires across sleep.
    return time.clock_gettime(time.CLOCK_BOOTTIME)


def box(*children, vertical=False, gap=0, **kwargs):
    layout = Gtk.Box(orientation=VERTICAL if vertical else Gtk.Orientation.HORIZONTAL,
                     spacing=gap, **kwargs)
    for child in children:
        layout.append(child)
    return layout


def label(text="", *classes, **kwargs):
    return Gtk.Label(label=text, xalign=0, css_classes=list(classes), **kwargs)


def button(text, icon, callback, *classes, hint=None, expand=False):
    item = Gtk.Button(css_classes=list(classes), hexpand=expand, valign=CENTER)
    if icon and text:
        item.set_child(box(Gtk.Image.new_from_icon_name(icon), Gtk.Label(label=text),
                           gap=8, halign=CENTER))
    elif icon:
        item.set_icon_name(icon)
    else:
        item.set_label(text)
    if hint:
        item.set_tooltip_text(hint)
    item.connect("clicked", lambda _: callback())
    return item


@dataclass(slots=True, repr=False)
class Prompt:
    dialog: Adw.Dialog
    first: Gtk.PasswordEntry
    repeat: Gtk.PasswordEntry
    reason: Gtk.Label
    creating: bool
    callback: Callable[[str], None]


class Clipboard:
    """Never clear another application's more recent clipboard selection."""
    def __init__(self, clipboard):
        self.clipboard = clipboard
        self.provider = None
        self.expires = 0

    def copy(self, text):
        data = GLib.Bytes.new(text.encode())
        providers = [Gdk.ContentProvider.new_for_bytes(mime, data)
                     for mime in ("text/plain;charset=utf-8", "text/plain")]
        # Offer the sensitivity hint first so a compositor caching only the
        # first advertised format retains the hint instead of the credentials.
        providers.insert(0, Gdk.ContentProvider.new_for_bytes(
            "x-kde-passwordManagerHint", GLib.Bytes.new(b"secret")))
        provider = Gdk.ContentProvider.new_union(providers)
        if not self.clipboard.set_content(provider):
            return False
        self.provider = provider
        self.expires = clock() + CLIPBOARD_SECONDS
        return True

    def clear(self):
        if self.provider is not None and self.clipboard.get_content() == self.provider:
            # Explicitly offer an empty string while we own the selection.
            blank = Gdk.ContentProvider.new_for_bytes(
                "text/plain;charset=utf-8", GLib.Bytes.new(b""))
            if not self.clipboard.set_content(blank):
                # GTK retains the previous content on failure. Recheck
                # ownership on the next tick before attempting another clear.
                self.expires = clock() + 1
                return False
        self.expires = 0
        self.provider = None
        return True


class ProfileBand(Gtk.Box):
    def do_snapshot(self, snapshot):
        width, height = self.get_width(), self.get_height()
        bounds = Graphene.Rect().init(0, 0, width, height)
        draw_fingerprint(snapshot.append_cairo(bounds), width, height,
                         self.get_root().has_css_class("pf-dark"))
        Gtk.Box.do_snapshot(self, snapshot)


def draw_fingerprint(cr, width, height, dark):
    # A decorative glyph. No biometric input or per-account data.
    # Fade into the background under the name and pronouns. Draw behind
    # the content so a long name still gets the full width of the band.
    rgb = (.77, .80, 1) if dark else (.23, .29, .73)
    fade = cairo.LinearGradient(width * 0.5, 0, width, 0)
    for position, opacity in ((0, 0), (0.5, 0.105), (1, 0.30)):
        fade.add_color_stop_rgba(position, *rgb, opacity)
    cr.set_source(fade)
    size = width * .394
    cr.translate(width * .80, height * .59)
    cr.rotate(.63)
    cr.scale(size / 59, size / 64)
    cr.translate(-32, -32)
    cr.set_line_width(.78)
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    # Broken elliptical ridges, with a loop bending towards the lower left.
    ridges = (
        (10, 11, 23, -2, 45, 0, 55, 14),
        (6, 16, 3, 21, 2, 26, 2, 33),
        (1, 42, 8, 35, 3, 26, 10, 16, 17, 7, 27, 4, 38, 7),
        (42, 8, 51, 12, 57, 19, 58, 31),
        (3, 45, 8, 41, 9, 36, 9, 30, 10, 19, 18, 11, 29, 10,
         43, 9, 53, 18, 54, 30, 54, 35, 56, 38, 59, 40),
        (6, 48, 16, 40, 10, 30, 16, 22, 21, 14, 33, 11, 42, 17),
        (46, 20, 53, 27, 47, 35, 56, 43),
        (9, 51, 15, 46, 17, 41, 17, 33),
        (18, 28, 22, 14, 45, 15, 46, 31, 47, 39, 49, 43, 54, 47),
        (12, 54, 19, 48, 21, 41, 21, 32, 21, 20, 40, 18, 42, 32,
         43, 40, 45, 46, 51, 51),
        (16, 56, 21, 51, 24, 45, 25, 38),
        (25, 33, 25, 24, 37, 24, 38, 32, 39, 42, 42, 48, 48, 54),
        (19, 59, 27, 52, 29, 42, 29, 33, 29, 30, 33, 30, 34, 33,
         34, 37, 35, 41, 36, 44),
        (38, 48, 40, 52, 42, 55, 45, 57),
        (23, 61, 29, 55, 31, 49, 32, 43),
        (28, 62, 33, 56, 34, 53, 34, 49),
        (35, 54, 36, 56, 38, 59, 41, 61),
    )
    for ridge in ridges:
        cr.move_to(*ridge[:2])
        for pos in range(2, len(ridge), 6):
            cr.curve_to(*ridge[pos:pos + 6])
    cr.stroke()


class Window(Adw.Window):
    def __init__(self, loop):
        super().__init__(title="PersonaForge", default_width=568, default_height=652,
                         resizable=False)
        manager = Adw.StyleManager.get_default()
        self._appearance(manager)
        self._style_handler = manager.connect("notify::dark", self._appearance)
        self.loop = loop
        self.vault = None
        self.busy = False
        self.prompt = None
        self.active_dialog = None
        self.clip_warned = False
        self.reveal_until = 0
        self.last_active = clock()
        self.clip = Clipboard(self.get_clipboard())
        self.toast = Adw.ToastOverlay()
        self.set_content(self.toast)
        self.pages = Gtk.Stack()
        self.toast.set_child(self.pages)
        self.pages.add_named(self._identity_page(), "identity")
        self.pages.add_named(self._history_page(), "history")
        self._show(generate())
        self.connect("close-request", self._quit)
        self._watch_activity(self)
        keys = Gtk.EventControllerKey()
        keys.connect("key-pressed", self._key)
        self.add_controller(keys)
        GLib.timeout_add_seconds(1, self._tick)

    def _watch_activity(self, window):
        window.connect("notify::is-active", self._focus_changed)
        # Capture input even when a text field or a dialog consumes it.
        for controller, signal in (
            (Gtk.EventControllerKey(), "key-pressed"),
            (Gtk.GestureClick(), "pressed"),
            (Gtk.EventControllerScroll(flags=Gtk.EventControllerScrollFlags.BOTH_AXES), "scroll"),
        ):
            controller.set_propagation_phase(Gtk.PropagationPhase.CAPTURE)
            controller.connect(signal, self._activity)
            window.add_controller(controller)

    def _appearance(self, manager, *_):
        # GTK media queries can report light even when Adwaita has applied
        # the explicit dark scheme from Plasma.
        if manager.get_dark():
            self.add_css_class("pf-dark")
        else:
            self.remove_css_class("pf-dark")

    def _identity_page(self):
        header = Adw.HeaderBar(show_title=False, css_classes=["flat"])
        header.pack_start(box(Gtk.Image(icon_name="personaforge", pixel_size=24),
                              label("PersonaForge", "heading"), gap=8,
                              margin_start=6))
        self.lock_button = button("", "system-lock-screen-symbolic", self._lock,
                                  "flat", hint="Lock history (Ctrl+L)")
        header.pack_end(self.lock_button)
        header.pack_end(button("History", "document-open-recent-symbolic",
                               self._history, "flat"))
        self.service = Gtk.Entry(placeholder_text="Website or service name",
                                 hexpand=True, max_length=100)
        self.service.set_enable_undo(False)
        self.service.set_input_hints(Gtk.InputHints.NO_SPELLCHECK | Gtk.InputHints.NO_EMOJI)
        self.service.connect("activate", lambda _: self._save())
        self.new_button = button("New identity", "media-playlist-shuffle-symbolic",
                                 self._new, "suggested-action", "action",
                                 hint="Generate a fresh identity (Ctrl+N)")
        service = box(self.service, self.new_button, gap=10)
        self.initials = Gtk.Label(css_classes=["monogram"], valign=CENTER)
        self.full_name = label("", "name", wrap=True, wrap_mode=Pango.WrapMode.WORD_CHAR)
        self.name_menu = Gtk.MenuButton(icon_name="document-edit-symbolic", has_frame=False,
                                        valign=CENTER, css_classes=["pronouns"],
                                        tooltip_text="Choose a name prefix or suffix")
        self.name_menu.set_popover(Gtk.Popover())
        name = box(self.full_name, self.name_menu, gap=5)
        self.birthday = label("", "birth", wrap=True)
        self.pronouns = Gtk.MenuButton(has_frame=False, always_show_arrow=True,
                                       valign=CENTER, css_classes=["pronouns"],
                                       tooltip_text="Choose pronouns")
        choices = Gtk.Grid(column_homogeneous=True, row_spacing=2, column_spacing=2)
        for i, choice in enumerate(PRONOUNS):
            option = button(choice, None, lambda value=choice: self._set_pronouns(value), "flat")
            choices.attach(option, i % 2, i // 2, 1, 1)
        self.pronouns.set_popover(Gtk.Popover(child=choices))
        self.saved_pronouns = label("", "birth", wrap=True, wrap_mode=Pango.WrapMode.WORD_CHAR)
        self.pronoun_sep = label("·", "birth")
        subtitle = box(self.birthday, self.pronoun_sep, self.pronouns, self.saved_pronouns,
                       gap=6)
        band = ProfileBand(css_classes=["profile"], overflow=Gtk.Overflow.HIDDEN)
        band.append(box(self.initials, box(name, subtitle, vertical=True, hexpand=True,
                                           gap=2, valign=CENTER), gap=14, hexpand=True,
                        css_classes=["profile-text"]))
        self.details = Gtk.Grid(row_spacing=8, column_spacing=22, css_classes=["details"])
        self.fields = []
        for i, title in enumerate(("Lives in", "Born in", "Profession", "Education",
                                   "Hobbies", "Interests")):
            key = label(title, "descriptor", valign=Gtk.Align.START)
            value = label("", "detail-value", hexpand=True, wrap=True,
                          wrap_mode=Pango.WrapMode.WORD_CHAR)
            self.details.attach(key, 0, i, 1, 1)
            self.details.attach(value, 1, i, 1, 1)
            self.fields.append((key, value))
        self.username = label("", "value", hexpand=True, wrap=True,
                              wrap_mode=Pango.WrapMode.CHAR)
        self.password = label("", "value", hexpand=True, wrap=True,
                              wrap_mode=Pango.WrapMode.CHAR, width_chars=15)
        self.eye = button("", "view-reveal-symbolic", self._reveal, "flat",
                          hint="Show password for 15 seconds")
        self.refresh_user = button("", "view-refresh-symbolic",
                                   lambda: self._refresh("username"), "flat",
                                   hint="Generate another username")
        self.refresh_password = button("", "view-refresh-symbolic",
                                       lambda: self._refresh("password"), "flat",
                                       hint="Generate another password")
        account = box(box(label("Username", "field"), self.username, vertical=True, gap=3),
                      self.refresh_user,
                      button("", "edit-copy-symbolic", lambda: self._copy("Username"),
                             "flat", hint="Copy username"), css_classes=["row"])
        secret = box(box(label("Password", "field"), self.password, vertical=True, gap=3),
                     self.refresh_password, self.eye, css_classes=["row"])
        actions = box(button("Copy identity", "edit-copy-symbolic", lambda: self._copy("Identity"),
                             "action", "copy", expand=True,
                             hint="Copy the profile, username and service without the password"),
                      button("Copy password", "dialog-password-symbolic",
                             lambda: self._copy("Password"), "action", "copy",
                             expand=True, hint="Copy only the password"),
                      gap=10, homogeneous=True, css_classes=["buttons"])
        card = box(band, self.details, Gtk.Separator(margin_start=20, margin_end=20),
                   account, Gtk.Separator(margin_start=20, margin_end=20),
                   secret, actions, vertical=True, css_classes=["card", "identity"],
                   overflow=Gtk.Overflow.HIDDEN)
        self.save = button("Save to history", "document-save-symbolic",
                           self._save, "flat", expand=True)
        export = button("Export to KeePass", "document-send-symbolic",
                        self._export, "flat", expand=True)
        body = box(service, card, box(self.save, export, homogeneous=True),
                   vertical=True, gap=14, css_classes=["body", "identity-body"])
        scroll = Gtk.ScrolledWindow(hscrollbar_policy=Gtk.PolicyType.NEVER, vexpand=True,
                                   child=Adw.Clamp(child=body, maximum_size=560,
                                                   tightening_threshold=520, valign=CENTER))
        return box(header, scroll, vertical=True)

    def _history_page(self):
        header = Adw.HeaderBar(title_widget=label("Saved identities", "heading"))
        header.pack_start(button("", "go-previous-symbolic", self._back, "flat",
                                 hint="Back to identity"))
        header.pack_end(button("Lock", "system-lock-screen-symbolic", self._lock, "flat"))
        self.find = Gtk.SearchEntry(placeholder_text="Search by service, name or username")
        self.find.set_enable_undo(False)
        self.find.connect("search-changed", lambda _: self._list())
        self.rows = Gtk.ListBox(valign=Gtk.Align.START, selection_mode=Gtk.SelectionMode.NONE, css_classes=["boxed-list"])
        self.rows.connect("row-activated", lambda _, row: self._show(row.account))
        scroll = Gtk.ScrolledWindow(hscrollbar_policy=Gtk.PolicyType.NEVER, vexpand=True,
                                   child=self.rows)
        body = box(self.find, scroll, vertical=True, gap=12, css_classes=["body"])
        return box(header, Adw.Clamp(child=body, vexpand=True, maximum_size=560), vertical=True)

    def _show(self, item):
        self.current = item
        self._hide_password()
        self.service.set_text(item.service)
        self.initials.set_text(item.first[0] + item.last[0])
        self._display_name()
        day = item.birthday
        subtitle = f"{day:%b} {day.day}, {day.year}  ·  Age {age_on(day, date.today())}"
        if item.gender:
            subtitle += f"  ·  {item.gender}"
        self.birthday.set_text(subtitle)
        details = (item.residence, item.birthplace, item.profession, item.education,
                   ", ".join(item.hobbies), ", ".join(item.interests))
        for (key, value), text in zip(self.fields, details, strict=True):
            key.set_visible(bool(text))
            value.set_visible(bool(text))
            value.set_text(text)
        self.details.set_visible(any(details))
        self.username.set_text(item.username)
        self._back()

    def _display_name(self):
        self.full_name.set_text(self.current.full_name)
        self.full_name.set_tooltip_text(self.current.full_name)

    def _name_choices(self):
        item = self.current
        age = age_on(item.birthday, date.today())
        return {
            "prefix": ("", *prefixes(item.gender, item.profession, item.education)),
            "suffix": ("", *(s for s in SUFFIXES if s != "Sr." or age >= 45)),
        }

    def _name_options(self):
        options = box(vertical=True, gap=6)
        for field, values in self._name_choices().items():
            options.append(label(field.capitalize(), "caption-heading"))
            row = box(homogeneous=True, css_classes=["linked"])
            for value in values:
                choice = Gtk.ToggleButton(label=value or "None")
                if row.get_first_child():
                    choice.set_group(row.get_first_child())
                choice.set_active(value == getattr(self.current, field))
                # The signal carries only a field and its public choice.
                choice.connect("toggled", self._set_name_part, field, value)
                row.append(choice)
            options.append(row)
        return options

    def _set_name_part(self, choice, field, value):
        if (not choice.get_active() or self.busy or not self.service.get_editable()
                or value not in self._name_choices().get(field, ())):
            return
        if value != getattr(self.current, field):
            self._hide_password()
            self._clear_clipboard()
            self.current = replace(self.current, **{field: value})
            self._display_name()

    def _set_pronouns(self, choice):
        self.pronouns.popdown()
        if self.busy or not self.service.get_editable() or choice not in PRONOUNS:
            return
        if choice != self.current.pronouns:
            self._hide_password()
            self._clear_clipboard()
            self.current = replace(self.current, pronouns=choice)
            self.pronouns.set_label(choice)

    def _back(self):
        self.pages.set_visible_child_name("identity")
        self.rows.remove_all()
        saved = self.vault is not None and self.current in self.vault.entries()
        self.name_menu.popdown()
        self.name_menu.set_visible(not saved)
        self.name_menu.get_popover().set_child(None if saved else self._name_options())
        pronouns = self.current.pronouns
        self.pronouns.popdown()
        self.pronoun_sep.set_visible(bool(pronouns))
        self.pronouns.set_label("" if saved else pronouns)
        self.pronouns.set_visible(bool(pronouns) and not saved)
        self.saved_pronouns.set_text(pronouns if saved else "")
        self.saved_pronouns.set_visible(bool(pronouns) and saved)
        self.save.set_sensitive(not saved)
        self.lock_button.set_visible(self.vault is not None)
        self.service.set_editable(not saved)
        self.refresh_user.set_visible(not saved)
        self.refresh_password.set_visible(not saved)
        self.new_button.grab_focus()

    def _new(self):
        service = self.service.get_text() if self.service.get_editable() else ""
        try:
            self._show(generate(service))
        except ValueError as exc:
            self._message(str(exc))

    def _refresh(self, field):
        if self.busy or not self.service.get_editable():
            return
        self._hide_password()
        self._clear_clipboard()
        if field == "username":
            self.current = replace(self.current, username=new_username(self.current))
            self.username.set_text(self.current.username)
        else:
            self.current = replace(self.current, password=new_password())
            self._message("New password generated")

    def _message(self, text):
        self.toast.add_toast(Adw.Toast(title=text, timeout=3, use_markup=False))

    def _item(self, require_service=False):
        try:
            service = clean_service(self.service.get_text())
            if require_service and not service:
                raise ValueError("Enter a website or service name first.")
            return replace(self.current, service=service)
        except ValueError as exc:
            self._message(str(exc))
            self.service.grab_focus()
            return None

    def _copy(self, field):
        item = self._item()
        if item:
            text = {"Username": item.username, "Identity": item.summary(),
                    "Password": item.password}[field]
            if self.clip.copy(text):
                self.clip_warned = False
                self._message(f"{field} copied")
            else:
                self._message("The clipboard is unavailable.")

    def _clear_clipboard(self):
        if self.clip.clear():
            self.clip_warned = False
        elif not self.clip_warned:
            self.clip_warned = True
            self._message("Could not clear the clipboard. Retrying…")

    def _hide_password(self):
        self.reveal_until = 0
        self.password.set_text("•" * 16)
        self.eye.set_icon_name("view-reveal-symbolic")
        self.eye.set_tooltip_text("Show password for 15 seconds")

    def _reveal(self):
        if self.reveal_until:
            self._hide_password()
        else:
            self.reveal_until = clock() + REVEAL_SECONDS
            self.password.set_text(self.current.password)
            self.eye.set_icon_name("view-conceal-symbolic")
            self.eye.set_tooltip_text("Hide password")

    def _work(self, action, done):
        """Keep the main loop responsive during Argon2 and file I/O."""
        self.busy = True
        self.pages.set_sensitive(False)
        self.set_cursor_from_name("wait")

        def finish(result, error):
            self.busy = False
            self.pages.set_sensitive(True)
            self.set_cursor(None)
            # A suspended worker must not reopen an expired session. On an
            # uncertain history commit, discard the view of the old records.
            if (clock() - self.last_active >= LOCK_SECONDS or
                    (self.vault is not None and self.vault.closed)):
                if isinstance(result, Vault):
                    result.close()
                self._lock()
                self._message(error or "Session expired. Check your saved files.")
            elif error:
                self._message(error)
            else:
                done(result)
            self.pages.set_opacity(1)
            return GLib.SOURCE_REMOVE

        def worker():
            try:
                result = action()
            except VaultError as exc:
                GLib.idle_add(finish, None, str(exc))
            except Exception:
                GLib.idle_add(finish, None, "Could not complete the operation.")
            else:
                GLib.idle_add(finish, result, None)

        threading.Thread(target=worker).start()

    def _present_dialog(self, dialog):
        # Adwaita can use a separate modal window for a nonresizable
        # parent. Track both presentation modes for locking and expiry.
        self.active_dialog = dialog
        dialog.connect("closed", self._dialog_closed)
        dialog.present(self)
        root = dialog.get_root()
        if isinstance(root, Gtk.Window) and root != self:
            # A standalone modal can be destroyed without Adw.Dialog::closed
            # (for example after force_close). Clear sensitive data either way.
            dialog.connect("unmap", self._dialog_closed)
            self._watch_activity(root)

    def _dialog_closed(self, dialog):
        if self.active_dialog == dialog:
            self.active_dialog = None
        self._forget_prompt(dialog)

    def _forget_prompt(self, dialog):
        prompt = self.prompt
        if prompt and prompt.dialog == dialog:
            self.prompt = None
            prompt.first.set_text("")
            prompt.repeat.set_text("")

    def _cancel_prompt(self):
        if self.prompt:
            dialog = self.prompt.dialog
            self._forget_prompt(dialog)
            dialog.close()

    def _submit_prompt(self, *_):
        if self._expire(clock()) or not self.prompt or self.busy:
            return
        p = self.prompt
        value = p.first.get_text()
        if p.creating and len(value.strip()) < 12:
            p.reason.set_text("Use at least 12 characters.")
        elif p.creating and value != p.repeat.get_text():
            p.reason.set_text("The passphrases do not match.")
        elif not value:
            p.reason.set_text("Enter your passphrase.")
        else:
            self._cancel_prompt()
            p.callback(value)
            return
        p.reason.set_visible(True)

    def _next_field(self, *_):
        if self.prompt and self.prompt.creating:
            self.prompt.repeat.grab_focus()
        else:
            self._submit_prompt()

    def _passphrase(self, title, explanation, verb, creating, callback):
        self._hide_password()
        dialog = Adw.Dialog(title=title, content_width=390)
        first = Gtk.PasswordEntry(placeholder_text="Passphrase", show_peek_icon=True)
        repeat = Gtk.PasswordEntry(placeholder_text="Repeat passphrase", show_peek_icon=True,
                                   visible=creating)
        for entry in (first, repeat):
            entry.set_enable_undo(False)
        reason = label("", "error", wrap=True, visible=False)
        # Store the operation only on the active prompt. Widget handlers
        # must not capture account objects after the dialog is dismissed.
        self.prompt = Prompt(dialog, first, repeat, reason, creating, callback)
        controls = box(button("Cancel", None, self._cancel_prompt, expand=True),
                       button(verb, None, self._submit_prompt, "suggested-action", expand=True),
                       gap=10, homogeneous=True)
        dialog.set_child(box(Adw.HeaderBar(css_classes=["flat"]),
                             box(label(explanation, wrap=True), first, repeat, reason, controls,
                                 vertical=True, gap=12, css_classes=["body"]), vertical=True))
        first.connect("activate", self._next_field)
        repeat.connect("activate", self._submit_prompt)
        dialog.set_focus(first)
        self._present_dialog(dialog)

    def _open(self, done):
        if self.vault:
            done()
            return
        try:
            creating = not Vault.exists()
        except VaultError as exc:
            self._message(str(exc))
            return

        def opened(vault):
            self.vault = vault
            self.lock_button.set_visible(True)
            self.last_active = clock()
            done()

        self._passphrase("Create encrypted history" if creating else "Unlock history",
                         "Choose at least 12 characters. Only accounts you save go into this "
                         "KeePass database. A lost passphrase cannot be recovered." if creating
                         else "Enter the passphrase for your local KeePass history.",
                         "Create" if creating else "Unlock", creating,
                         lambda pw: self._work(lambda: Vault.open(pw, create=creating), opened))

    def _save(self):
        item = self._item(require_service=True)
        if item:
            def saved(_):
                self._show(item)
                self._message("Saved to encrypted history")

            self._open(lambda: self._work(lambda: self.vault.add(item), saved))

    def _history(self):
        self._hide_password()
        def show():
            self.find.set_text("")
            self.pages.set_visible_child_name("history")
            self._list()
            self.find.grab_focus()
        self._open(show)

    def _list(self):
        self.rows.remove_all()
        if not self.vault or self.pages.get_visible_child_name() != "history":
            return
        query = self.find.get_text().strip().casefold()
        for item in self.vault.entries():
            if query not in item.summary().casefold():
                continue
            row = Adw.ActionRow(title=item.service, subtitle=f"{item.full_name}  ·  {item.username}",
                                use_markup=False, activatable=True, title_lines=1, subtitle_lines=1)
            row.account = item
            row.add_suffix(button("", "edit-delete-symbolic", lambda i=item: self._remove(i),
                                  "flat", hint="Delete from history"))
            self.rows.append(row)
        if self.rows.get_row_at_index(0) is None:
            self.rows.set_placeholder(label("No matches" if query else "No saved identities yet",
                                            "dim-label", halign=CENTER, margin_top=30))

    def _remove(self, item):
        dialog = Adw.AlertDialog(heading="Delete saved identity?",
                                 body=f"This will remove {item.username} for {item.service} "
                                      "from local history. This cannot be undone.")
        dialog.add_response("cancel", "Cancel")
        dialog.add_response("delete", "Delete")
        dialog.set_response_appearance("delete", Adw.ResponseAppearance.DESTRUCTIVE)

        def removed(_):
            if item == self.current:
                self._show(generate())
                self._history()
            self._list()

        def respond(_, answer):
            if answer == "delete" and self.vault:
                self._work(lambda: self.vault.remove(item), removed)

        dialog.connect("response", respond)
        self._present_dialog(dialog)

    def _export(self):
        item = self._item(require_service=True)
        if not item:
            return

        def exported(path):
            dialog = Adw.AlertDialog(heading="KeePass file saved",
                                     body="Open this encrypted file in KeePass or KeePassXC.\n\n"
                                          + str(path))
            dialog.add_response("close", "Done")
            dialog.add_response("copy", "Copy path")
            dialog.connect("response", lambda _, answer:
                           self.clip.copy(str(path)) if answer == "copy" else None)
            self._present_dialog(dialog)

        self._passphrase("Export to KeePass", "Protect this account with a new passphrase of "
                         "at least 12 characters. The encrypted .kdbx file goes in "
                         "~/.local/share/personaforge/.", "Export", True,
                         lambda pw: self._work(lambda: export_entry(item, pw), exported))

    def _lock(self):
        if self.prompt:
            self._cancel_prompt()
        elif self.active_dialog:
            self.active_dialog.close()
        self._clear_clipboard()
        self._hide_password()
        if self.vault:
            was_saved = not self.service.get_editable()
            self.vault.close()
            self.vault = None
            self.find.set_text("")
            if was_saved:
                self._show(generate())
            else:
                self._back()
            self._message("History locked")

    def _expire(self, now):
        if self.clip.expires and now >= self.clip.expires:
            self._clear_clipboard()
        if self.reveal_until and now >= self.reveal_until:
            self._hide_password()
        if now - self.last_active < LOCK_SECONDS:
            return False
        if self.busy:
            # Do not mutate a vault on the worker thread. Hide the page now
            # and close the vault on the main loop when the write completes.
            self.pages.set_opacity(0)
            return True
        if self.vault or self.prompt or self.active_dialog:
            self._lock()
            return True
        return False

    def _tick(self):
        self._expire(clock())
        return GLib.SOURCE_CONTINUE

    def _focus_changed(self, *_):
        self._hide_password()
        if self.prompt:
            for entry in (self.prompt.first, self.prompt.repeat):
                field = entry.get_delegate()
                if isinstance(field, Gtk.Text):
                    field.set_visibility(False)
        self._expire(clock())

    def _activity(self, controller, *_):
        # Input can precede a delayed timer when waking from suspend.
        now = clock()
        if self._expire(now):
            if isinstance(controller, Gtk.Gesture):
                controller.set_state(Gtk.EventSequenceState.CLAIMED)
            return True
        if not self.busy:
            self.last_active = now
        return False

    def _key(self, _controller, key, _code, state):
        if self.busy or self.active_dialog:
            return False
        if state & Gdk.ModifierType.CONTROL_MASK:
            if key == Gdk.KEY_l and self.vault:
                self._lock()
                return True
            if key == Gdk.KEY_n:
                self._new()
                return True
        if key == Gdk.KEY_Escape:
            self._hide_password()
            self._back()
            return True
        return False

    def _quit(self, *_):
        if self.busy:
            return True
        if self.prompt:
            self._cancel_prompt()
        elif self.active_dialog:
            self.active_dialog.close()
        self.clip.clear()
        if self.vault:
            self.vault.close()
        Adw.StyleManager.get_default().disconnect(self._style_handler)
        self.loop.quit()
        return False


def run():
    GLib.set_prgname("personaforge")
    GLib.set_application_name("PersonaForge")
    Adw.init()
    follow_desktop()
    css = Gtk.CssProvider()
    css.load_from_path(str(Path(__file__).with_name("style.css")))
    Gtk.StyleContext.add_provider_for_display(Gdk.Display.get_default(), css,
                                              Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
    loop = GLib.MainLoop()
    window = Window(loop)
    window.present()
    loop.run()
