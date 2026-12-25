"""Integration tests with real, temporary KDBX files and optional KeePassXC."""

from dataclasses import replace
from io import BytesIO
import os
from pathlib import Path
import shutil
import stat
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from pykeepass import PyKeePass

from personaforge.identity import Identity, generate
from personaforge.vault import UncertainWrite, Vault, VaultError, export_entry


PASSPHRASE = "a temporary test phrase!"


class VaultTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        home = self.enterContext(patch.dict(os.environ, HOME=temp.name))
        self.base = Path(home["HOME"]) / ".local/share"
        self.base.mkdir(parents=True)
        self.folder = self.base / "personaforge"
        self.path = self.folder / "history.kdbx"
        self.item = generate('Café "work" & friends')

    def test_explicit_opt_in(self):
        self.assertFalse(Vault.exists())
        with self.assertRaises(VaultError):
            Vault.open(PASSPHRASE, create=False)
        with self.assertRaises(VaultError):
            Vault.open("short", create=True)
        with self.assertRaises(VaultError):
            export_entry(self.item, "     too short    ")
        with self.assertRaises(VaultError):
            export_entry(generate(), PASSPHRASE)
        self.assertFalse(self.folder.exists())

    def test_history(self):
        vault = Vault.open(PASSPHRASE, create=True)
        self.assertTrue(Vault.exists())
        self.assertEqual(vault.entries(), [])
        with self.assertRaises(VaultError):
            vault.add(generate())
        second = generate(self.item.service)
        vault.add(self.item)
        first_save = self.path.read_bytes()
        vault.add(second)
        vault.add(second)
        self.assertEqual(vault.entries(), [second, self.item])
        self.assertEqual(stat.S_IMODE(self.folder.stat().st_mode), 0o700)
        self.assertEqual(stat.S_IMODE(self.path.stat().st_mode), 0o600)
        self.assertEqual(list(self.folder.iterdir()), [self.path])
        vault.close()
        with self.assertRaises(VaultError):
            vault.entries()
        with self.assertRaises(VaultError):
            vault.add(self.item)
        with self.assertRaises(VaultError):
            Vault.open("not the passphrase", create=False)
        vault = Vault.open(PASSPHRASE, create=False)
        self.assertEqual(vault.entries(), [second, self.item])
        vault.remove(second)
        self.assertEqual(Vault.open(PASSPHRASE, create=False).entries(), [self.item])
        # Fresh salt, master seed, IV, and inner stream key on each write.
        before = PyKeePass(BytesIO(first_save), password=PASSPHRASE)
        after = PyKeePass(self.path, password=PASSPHRASE)
        self.assertIs(before.entries[0].autotype_enabled, False)
        self.assertIs(after.entries[0].autotype_enabled, False)
        self.assertNotEqual(before.database_salt, after.database_salt)
        for key in ("master_seed", "encryption_iv"):
            self.assertNotEqual(before.kdbx.header.value.dynamic_header[key].data,
                                after.kdbx.header.value.dynamic_header[key].data)
        self.assertNotEqual(before.payload.inner_header.protected_stream_key.data,
                            after.payload.inner_header.protected_stream_key.data)

    def test_legacy_auto_type_disabled_only_on_explicit_save(self):
        original_save = PyKeePass.save

        def legacy_save(db, stream):
            # Simulate the former PyKeePass default on fresh synthetic data.
            db.entries[0].autotype_enabled = True
            return original_save(db, stream)

        vault = Vault.open(PASSPHRASE, create=True)
        with patch.object(PyKeePass, "save", legacy_save):
            vault.add(self.item)
        vault.close()
        old = self.path.read_bytes()
        self.assertIs(PyKeePass(self.path, password=PASSPHRASE).entries[0].autotype_enabled, True)
        vault = Vault.open(PASSPHRASE, create=False)
        self.assertEqual(vault.entries(), [self.item])
        self.assertEqual(self.path.read_bytes(), old)
        vault.add(generate("New account"))
        vault.close()
        db = PyKeePass(self.path, password=PASSPHRASE)
        self.assertEqual([entry.autotype_enabled for entry in db.entries], [False, False])
        self.assertEqual(db.entries[0].password, self.item.password)

    def test_legacy_history_and_new_profile_coexist(self):
        old = Identity("Older account", self.item.first, self.item.middle, self.item.last,
                       self.item.birthday, self.item.username, self.item.password)
        old_properties = {
            "First name": old.first,
            "Middle name": old.middle,
            "Last name": old.last,
            "Birthday": old.birthday.isoformat(),
        }
        vault = Vault.open(PASSPHRASE, create=True)
        vault.add(old)
        vault.close()
        original = self.path.read_bytes()
        db = PyKeePass(BytesIO(original), password=PASSPHRASE)
        self.assertEqual(db.entries[0].custom_properties, old_properties)

        vault = Vault.open(PASSPHRASE, create=False)
        self.assertEqual(vault.entries(), [old])
        self.assertEqual(self.path.read_bytes(), original)
        vault.add(self.item)
        vault.close()
        vault = Vault.open(PASSPHRASE, create=False)
        self.assertEqual(vault.entries(), [self.item, old])
        path = export_entry(vault.entries()[1], PASSPHRASE)
        db = PyKeePass(path, password=PASSPHRASE)
        self.assertEqual(len(db.entries), 1)
        self.assertEqual(db.entries[0].custom_properties, old_properties)
        self.assertEqual(db.entries[0].notes, old.summary())
        self.assertEqual(db.entries[0].password, old.password)

    def test_110_gender_survives_without_inventing_pronouns(self):
        old = replace(self.item, gender="Nonbinary", pronouns="", prefix="", suffix="",
                      profession="", education="", residence_zip="", birth_zip="")
        vault = Vault.open(PASSPHRASE, create=True)
        vault.add(old)
        vault.close()
        vault = Vault.open(PASSPHRASE, create=False)
        self.assertEqual(vault.entries(), [old])
        db = PyKeePass(export_entry(vault.entries()[0], PASSPHRASE), password=PASSPHRASE)
        self.assertNotIn("Pronouns", db.entries[0].custom_properties)
        self.assertEqual(db.entries[0].get_custom_property("Gender"), old.gender)
        self.assertEqual(db.entries[0].notes, old.summary())
        vault.close()

    def test_111_profile_and_credentials_survive_new_save_and_export(self):
        old = replace(self.item, prefix="", suffix="", profession="", education="",
                      residence_zip="", birth_zip="",
                      username="previous.handle", gender="Nonbinary", pronouns="they/them")
        vault = Vault.open(PASSPHRASE, create=True)
        vault.add(old)
        vault.close()
        original = self.path.read_bytes()
        previous = PyKeePass(BytesIO(original), password=PASSPHRASE).entries[0]
        extra = {"Prefix", "Suffix", "Profession", "Education"}
        self.assertTrue(extra.isdisjoint(previous.custom_properties))

        vault = Vault.open(PASSPHRASE, create=False)
        self.assertEqual(vault.entries(), [old])
        self.assertEqual(self.path.read_bytes(), original)
        partial = replace(generate("Another account"), prefix="", suffix="",
                          profession="Translator", education="")
        vault.add(partial)
        vault.close()
        reopened = Vault.open(PASSPHRASE, create=False)
        self.assertEqual(reopened.entries(), [partial, old])
        exported = export_entry(reopened.entries()[1], PASSPHRASE)
        reopened.close()

        history = PyKeePass(self.path, password=PASSPHRASE).entries
        self.assertEqual(extra.intersection(history[1].custom_properties), {"Profession"})
        for entry in (history[0], PyKeePass(exported, password=PASSPHRASE).entries[0]):
            self.assertEqual(entry.custom_properties, previous.custom_properties)
            self.assertEqual(entry.notes, previous.notes)
            self.assertEqual(entry.title, old.service)
            self.assertEqual(entry.username, old.username)
            self.assertEqual(entry.password, old.password)

    def test_113_profiles_and_independent_postal_codes(self):
        old = replace(self.item, city="Boston", state="Massachusetts", residence_zip="",
                      birth_city="São Paulo", birth_state="São Paulo", birth_country="Brazil",
                      birth_zip="")
        vault = Vault.open(PASSPHRASE, create=True)
        vault.add(old)
        vault.close()
        original = self.path.read_bytes()
        vault = Vault.open(PASSPHRASE, create=False)
        self.assertEqual(vault.entries(), [old])
        self.assertEqual(self.path.read_bytes(), original)
        residence = replace(old, service="Residence only", residence_zip="02108")
        birth = replace(old, service="Birth only", birth_zip="01310-100")
        both = replace(residence, service="Both codes", birth_city="Montréal",
                       birth_state="Quebec", birth_country="Canada", birth_zip="H2Y 1C6")
        vault.add(residence)
        vault.add(birth)
        vault.add(both)
        vault.close()

        reopened = Vault.open(PASSPHRASE, create=False)
        records = reopened.entries()[::-1]
        reopened.close()
        self.assertEqual(records, [old, residence, birth, both])
        history = PyKeePass(self.path, password=PASSPHRASE).entries
        expected = ({}, {"Residence postal code": "02108"}, {"Birth postal code": "01310-100"},
                    {"Residence postal code": "02108", "Birth postal code": "H2Y 1C6"})
        for item, saved, codes in zip(records, history, expected, strict=True):
            exported = PyKeePass(export_entry(item, PASSPHRASE), password=PASSPHRASE)
            for entry in (saved, exported.entries[0]):
                properties = entry.custom_properties
                self.assertEqual({key: properties[key] for key in properties
                                  if key in ("Residence postal code", "Birth postal code")}, codes)
                self.assertEqual(entry.notes, item.summary())
                self.assertEqual(entry.username, item.username)
                self.assertEqual(entry.password, item.password)

    def test_profile_properties_in_history_and_export(self):
        item = replace(self.item, city="Portland", state="Oregon", birth_city="San José",
                       birth_state="California", birth_country="United States", gender="Woman",
                       residence_zip="97205", birth_zip="95113",
                       pronouns="she/her", prefix="Prof.", suffix="Ph.D.",
                       profession="Research & development lead", education="Doctoral degree",
                       hobbies=("Pen, ink & paper", "Baking"), interests=("Art", "Astronomy"))
        vault = Vault.open(PASSPHRASE, create=True)
        vault.add(item)
        vault.close()
        saved = Vault.open(PASSPHRASE, create=False).entries()
        self.assertEqual(saved, [item])
        exported = export_entry(saved[0], PASSPHRASE)
        self.assertEqual(set(self.folder.iterdir()), {self.path, exported})
        for path in (self.path, exported):
            with self.subTest(path=path.name):
                data = path.read_bytes()
                for value in (item.prefix, item.suffix, item.profession, item.education,
                              item.service, item.username, item.password, PASSPHRASE):
                    self.assertNotIn(value, path.name)
                    self.assertNotIn(value.encode(), data)
                for code in (item.residence_zip, item.birth_zip):
                    self.assertNotIn(code.encode(), data)
                db = PyKeePass(path, password=PASSPHRASE)
                self.assertEqual(len(db.entries), 1)
                entry = db.entries[0]
                self.assertEqual(entry.custom_properties, {
                    "First name": item.first,
                    "Middle name": item.middle,
                    "Last name": item.last,
                    "Birthday": item.birthday.isoformat(),
                    "City": "Portland",
                    "State": "Oregon",
                    "Birth city": "San José",
                    "Birth state": "California",
                    "Birth country": "United States",
                    "Residence postal code": "97205",
                    "Birth postal code": "95113",
                    "Gender": "Woman",
                    "Pronouns": "she/her",
                    "Prefix": "Prof.",
                    "Suffix": "Ph.D.",
                    "Profession": "Research & development lead",
                    "Education": "Doctoral degree",
                    "Hobbies": "Pen, ink & paper\nBaking",
                    "Interests": "Art\nAstronomy",
                })
                self.assertEqual(entry.notes, item.summary())
                self.assertNotIn(item.password, entry.notes)
                self.assertEqual(entry.password, item.password)

    def test_sync_failure_before_publish_keeps_session_and_original(self):
        vault = Vault.open(PASSPHRASE, create=True)
        original = self.path.read_bytes()
        with patch("personaforge.vault.os.fsync", side_effect=OSError("test")):
            with self.assertRaises(VaultError) as failure:
                vault.add(self.item)
        self.assertNotIsInstance(failure.exception, UncertainWrite)
        self.assertFalse(vault.closed)
        self.assertEqual(vault.entries(), [])
        self.assertEqual(self.path.read_bytes(), original)
        self.assertEqual(list(self.folder.iterdir()), [self.path])

    def test_sync_failure_after_publish_warns_and_locks_stale_history(self):
        real_sync = os.fsync

        def fail_directory_sync(fd):
            if stat.S_ISDIR(os.fstat(fd).st_mode):
                raise OSError("private diagnostic")
            return real_sync(fd)

        with patch("personaforge.vault.os.fsync", side_effect=fail_directory_sync):
            with self.assertRaisesRegex(UncertainWrite, "History may have changed"):
                Vault.open(PASSPHRASE, create=True)
            with self.assertRaisesRegex(UncertainWrite, "Export may have succeeded") as result:
                export_entry(self.item, PASSPHRASE)
        self.assertNotIn("private diagnostic", str(result.exception))
        self.assertNotIn(self.item.service, str(result.exception))
        exports = list(self.folder.glob("PersonaForge-*.kdbx"))
        self.assertEqual(len(exports), 1)
        self.assertIn(exports[0].name, str(result.exception))
        vault = Vault.open(PASSPHRASE, create=False)
        vault.add(self.item)
        with patch("personaforge.vault.os.fsync", side_effect=fail_directory_sync):
            with self.assertRaisesRegex(UncertainWrite, "History may have changed"):
                vault.remove(self.item)
        self.assertTrue(vault.closed)
        with self.assertRaisesRegex(VaultError, "History is locked"):
            vault.entries()
        self.assertEqual(Vault.open(PASSPHRASE, create=False).entries(), [])

    def test_failed_or_concurrent_write(self):
        vault = Vault.open(PASSPHRASE, create=True)
        other = Vault.open(PASSPHRASE, create=False)
        vault.add(self.item)
        saved = self.path.read_bytes()
        with self.assertRaises(VaultError):
            other.add(generate("other session"))
        with self.assertRaises(VaultError):
            Vault.open(PASSPHRASE, create=True)
        with patch("personaforge.vault.os.replace", side_effect=OSError("test")):
            with self.assertRaises(VaultError):
                vault.remove(self.item)
        self.assertEqual(other.entries(), [])
        self.assertEqual(vault.entries(), [self.item])
        self.assertEqual(saved, self.path.read_bytes())
        self.assertEqual(list(self.folder.iterdir()), [self.path])
        self.path.write_bytes(saved[:-10])
        with self.assertRaises(VaultError):
            Vault.open(PASSPHRASE, create=False)

    def test_reject_unsafe_paths(self):
        target = self.base / "elsewhere"
        target.mkdir(mode=0o700)
        self.folder.symlink_to(target)
        with self.assertRaises(VaultError):
            export_entry(self.item, PASSPHRASE)
        self.assertEqual(list(target.iterdir()), [])
        self.folder.unlink()
        self.folder.mkdir(mode=0o700)
        self.path.symlink_to(target / "test")
        with self.assertRaises(VaultError):
            Vault.open(PASSPHRASE, create=False)
        with self.assertRaises(VaultError):
            Vault.open(PASSPHRASE, create=True)
        self.assertTrue(self.path.is_symlink())
        self.path.unlink()
        self.folder.chmod(0o755)
        with self.assertRaises(VaultError):
            Vault.exists()

    def test_single_export(self):
        first = export_entry(self.item, PASSPHRASE)
        second = export_entry(self.item, PASSPHRASE)
        self.assertFalse(Vault.exists())
        self.assertNotEqual(first, second)
        self.assertEqual(stat.S_IMODE(first.stat().st_mode), 0o600)
        data = first.read_bytes()
        for text in (self.item.service, self.item.username, self.item.password, PASSPHRASE):
            self.assertNotIn(text, first.name)
            self.assertNotIn(text.encode(), data)
        db = PyKeePass(first, password=PASSPHRASE)
        self.assertEqual(db.version[0], 4)
        self.assertEqual(db.kdf_algorithm, "argon2id")
        self.assertEqual(db.encryption_algorithm, "aes256")
        self.assertEqual(len(db.entries), 1)
        entry = db.entries[0]
        self.assertIs(entry.autotype_enabled, False)
        self.assertEqual(entry.uuid.version, 4)
        self.assertEqual(entry.title, self.item.service)
        self.assertEqual(entry.username, self.item.username)
        self.assertEqual(entry.password, self.item.password)
        self.assertEqual(entry.notes, self.item.summary())

    @unittest.skipUnless(shutil.which("keepassxc-cli"), "optional KeePassXC CLI")
    def test_keepassxc_interoperability(self):
        item = replace(self.item, service="Test account", birth_city="Montréal",
                       birth_state="Quebec", birth_country="Canada", birth_zip="H2Y 1C6",
                       city="Boston", state="Massachusetts", residence_zip="02108",
                       prefix="Mr.", suffix="Jr.", profession="Tour guide",
                       education="Bachelor’s degree",
                       hobbies=("Aquariums", "Drawing"), gender="Man", pronouns="he/him")
        vault = Vault.open(PASSPHRASE, create=True)
        vault.add(item)
        vault.close()
        expected = (item.username, item.password, item.summary(), item.birth_city,
                    *item.hobbies, item.gender, item.pronouns, item.prefix, item.suffix,
                    item.profession, item.education, item.residence_zip, item.birth_zip)
        for path in (self.path, export_entry(item, PASSPHRASE)):
            with self.subTest(path=path.name):
                result = subprocess.run(
                    ["keepassxc-cli", "show", "-q", "-s", "-a", "UserName", "-a", "Password",
                     "-a", "Notes", "-a", "Birth city", "-a", "Hobbies", "-a", "Gender",
                     "-a", "Pronouns", "-a", "Prefix", "-a", "Suffix", "-a", "Profession",
                     "-a", "Education", "-a", "Residence postal code", "-a", "Birth postal code",
                     path, item.service],
                    input=PASSPHRASE + "\n", capture_output=True, text=True, timeout=30, check=True,
                )
                self.assertEqual(result.stdout.strip(), "\n".join(expected))
