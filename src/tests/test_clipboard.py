"""Use an in-memory clipboard. Never touch the build user's selections."""
import unittest
from unittest.mock import patch

from personaforge.app import Clipboard


class Selection:
    current = None

    def get_content(self):
        return self.current

    def set_content(self, provider):
        self.current = provider
        return True


class ClipboardTests(unittest.TestCase):
    def test_sensitive_hint_and_expiry(self):
        clipboard = Selection()
        clip = Clipboard(clipboard)
        with patch("personaforge.app.clock", return_value=7):
            self.assertTrue(clip.copy("private text"))
        self.assertEqual(clip.expires, 37)
        original = clipboard.current
        formats = original.ref_formats().get_mime_types()
        self.assertEqual(formats[0], "x-kde-passwordManagerHint")
        self.assertIn("text/plain;charset=utf-8", formats)
        self.assertIn("text/plain", formats)
        clip.clear()
        self.assertIsNot(clipboard.current, original)
        self.assertIsNone(clip.provider)
        self.assertEqual(clip.expires, 0)

    def test_preserve_other_selection(self):
        clipboard = Selection()
        clip = Clipboard(clipboard)
        clip.copy("private text")
        replacement = object()
        clipboard.set_content(replacement)
        clip.clear()
        self.assertIs(clipboard.current, replacement)
        self.assertIsNone(clip.provider)

    def test_retry_after_clear_failure(self):
        selection = Selection()
        clip = Clipboard(selection)
        clip.copy("private text")
        with patch.object(selection, "set_content", return_value=False), \
             patch("personaforge.app.clock", return_value=80):
            self.assertFalse(clip.clear())
        self.assertEqual(clip.expires, 81)
        self.assertIs(clip.provider, selection.current)
        self.assertTrue(clip.clear())
        self.assertIsNone(clip.provider)
        self.assertEqual(clip.expires, 0)

    def test_retry_rechecks_selection_ownership(self):
        selection = Selection()
        clip = Clipboard(selection)
        clip.copy("private text")
        with patch.object(selection, "set_content", return_value=False):
            self.assertFalse(clip.clear())
        replacement = object()
        selection.set_content(replacement)
        self.assertTrue(clip.clear())
        self.assertIs(selection.current, replacement)
