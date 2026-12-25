"""Private, opt-in KDBX history. Exports never contain other accounts."""

from contextlib import ExitStack, contextmanager, suppress
from datetime import date
import fcntl
from io import BytesIO
import os
from pathlib import Path
from secrets import token_bytes, token_hex
import stat
from uuid import uuid4

from pykeepass import PyKeePass
from pykeepass.entry import Entry
from pykeepass.kdbx_parsing import kdf_uuids
from pykeepass.pykeepass import BLANK_DATABASE_LOCATION, BLANK_DATABASE_PASSWORD

from .identity import Identity, clean_service

_FOLDER = Path(".local/share/personaforge")
_HISTORY = "history.kdbx"
_MAX_BYTES = 16 * 1024 * 1024
# KDBX stores memory in bytes. RFC 9106 section 7.4, second recommendation.
_KDF = {"$UUID": kdf_uuids["argon2id"], "M": 64 * 1024**2, "I": 3, "P": 4, "V": 19}

# Store only supplied properties. Never invent details for older profiles.
_PROFILE_FIELDS = {
    "prefix": "Prefix",
    "suffix": "Suffix",
    "city": "City",
    "state": "State",
    "birth_city": "Birth city",
    "birth_state": "Birth state",
    "birth_country": "Birth country",
    "gender": "Gender",
    "pronouns": "Pronouns",
    "profession": "Profession",
    "education": "Education",
    # Keep postal codes as text, including leading zeros and local separators.
    "residence_zip": "Residence postal code",
    "birth_zip": "Birth postal code",
}
_PROFILE_LISTS = {"hobbies": "Hobbies", "interests": "Interests"}


class VaultError(Exception):
    """A message safe to display. Never expose a library error containing data."""


class UncertainWrite(VaultError):
    """The new file became visible but its durability could not be confirmed."""


@contextmanager
def _guard(message):
    try:
        yield
    except VaultError:
        raise
    except Exception:
        # PyKeePass and its parsers can raise untyped errors with field values.
        raise VaultError(message) from None


@contextmanager
def _folder(create=False):
    """Pin each directory. A symlink must never redirect a read or a write."""
    with ExitStack() as stack:
        parent = None
        for part in (Path.home(), *_FOLDER.parts):
            final = part == _FOLDER.name
            if create and final:
                with suppress(FileExistsError):
                    os.mkdir(part, 0o700, dir_fd=parent)
            flags = os.O_DIRECTORY | os.O_NOFOLLOW | (os.O_RDONLY if final else os.O_PATH)
            parent = os.open(part, flags, dir_fd=parent)
            stack.callback(os.close, parent)
        _check_private(os.fstat(parent))
        yield parent


def _check_private(info):
    if info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise VaultError("Check the owner and private permissions of the PersonaForge files.")


def _read(folder):
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    with os.fdopen(os.open(_HISTORY, flags, dir_fd=folder), "rb") as stream:
        info = os.fstat(stream.fileno())
        _check_private(info)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise VaultError("History must be a private, regular file.")
        data = stream.read(_MAX_BYTES + 1)
        if len(data) > _MAX_BYTES:
            raise VaultError("History is too large to open here. Open a copy in KeePass.")
        return data


def _publish(name, data, previous=None):
    """Commit only encrypted bytes, and reject stale edits from another session."""
    if len(data) > _MAX_BYTES:
        raise VaultError("History is full. Export the account to a separate file.")
    published = False
    try:
        with _folder(create=True) as folder:
            fcntl.flock(folder, fcntl.LOCK_EX | fcntl.LOCK_NB)
            tmp = f".{token_hex(16)}.tmp"
            flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW
            fd = os.open(tmp, flags, 0o600, dir_fd=folder)
            try:
                with os.fdopen(fd, "wb") as stream:
                    stream.write(data)
                    stream.flush()
                    os.fsync(stream.fileno())
                if previous is None:
                    # Publish a new file without overwriting an existing one.
                    os.link(tmp, name, src_dir_fd=folder, dst_dir_fd=folder, follow_symlinks=False)
                else:
                    if _read(folder) != previous:
                        raise VaultError("History changed in another session. Lock it and reopen it.")
                    os.replace(tmp, name, src_dir_fd=folder, dst_dir_fd=folder)
                published = True
            finally:
                with suppress(FileNotFoundError):
                    os.unlink(tmp, dir_fd=folder)
            os.fsync(folder)
    except OSError:
        if not published:
            raise
        # A failed directory sync does not roll back a completed link or rename.
        if name == _HISTORY:
            raise UncertainWrite("History may have changed. Reopen it and check before retrying.") from None
        raise UncertainWrite(f"Export may have succeeded. Check {name} before retrying.") from None


def _new(password):
    if len(password.strip()) < 12:
        raise VaultError("Use a passphrase of at least 12 characters.")
    # Load PyKeePass's bundled empty template. No intermediate file is created.
    db = PyKeePass(BLANK_DATABASE_LOCATION, password=BLANK_DATABASE_PASSWORD)
    db.password = password
    db.database_name = db.root_group.name = "PersonaForge"
    db.root_group.uuid = uuid4()
    return db


def _encode(db):
    if db.version != (4, 0) or db.encryption_algorithm != "aes256":
        raise VaultError("Unsupported KeePass database format.")
    # Service labels can match unrelated window titles in KeePass. Also update
    # legacy records on the next explicit save, leaving read-only opens untouched.
    for entry in db.entries:
        entry.autotype_enabled = False
    header = db.kdbx.header.value.dynamic_header
    params = header.kdf_parameters.data.dict
    for key, value in _KDF.items():
        params[key].value = value
    # Fedora 44's PyKeePass 4.1 keeps the original header bytes unless cleared.
    # Rotate before every write, including the first save of a template.
    db.kdbx.header.pop("data", None)
    params["S"].value = token_bytes(32)
    header.master_seed.data = token_bytes(32)
    header.encryption_iv.data = token_bytes(16)
    db.payload.inner_header.protected_stream_key.data = token_bytes(64)
    stream = BytesIO()
    db.save(stream)
    return stream.getvalue()


def _decode(data, password):
    # Reject unexpected KDF resource requests before running the actual KDF.
    header = PyKeePass(BytesIO(data), transformed_key=bytes(32), decrypt=False)
    if header.version != (4, 0) or header.encryption_algorithm != "aes256":
        raise VaultError("Expected a PersonaForge history database.")
    params = header.kdbx.header.value.dynamic_header.kdf_parameters.data.dict
    if any(params[key].value != value for key, value in _KDF.items()):
        raise VaultError("Unexpected history settings. Open a copy in KeePass.")
    return PyKeePass(BytesIO(data), password=password)


def _append(db, identity):
    service = clean_service(identity.service)
    if not service:
        raise VaultError("Enter a service before saving.")
    # Avoid passing user text through PyKeePass's XPath search expressions.
    entry = Entry(title=service, username=identity.username, password=identity.password,
                  notes=identity.summary(), autotype_enabled=False, kp=db)
    entry.uuid = uuid4()  # Avoid the machine identifier in a UUIDv1.
    entry.set_custom_property("First name", identity.first)
    entry.set_custom_property("Middle name", identity.middle)
    entry.set_custom_property("Last name", identity.last)
    entry.set_custom_property("Birthday", identity.birthday.isoformat())
    for attr, key in _PROFILE_FIELDS.items():
        if value := getattr(identity, attr):
            entry.set_custom_property(key, value)
    # One item per line preserves commas in individual labels.
    for attr, key in _PROFILE_LISTS.items():
        if values := getattr(identity, attr):
            entry.set_custom_property(key, "\n".join(values))
    db.root_group.append(entry)


def _identity(entry):
    field = entry.get_custom_property
    profile = {attr: field(key) or "" for attr, key in _PROFILE_FIELDS.items()}
    for attr, key in _PROFILE_LISTS.items():
        profile[attr] = tuple((field(key) or "").splitlines())
    item = Identity(clean_service(entry.title), field("First name"), field("Middle name"),
                    field("Last name"), date.fromisoformat(field("Birthday")),
                    entry.username, entry.password, **profile)
    if not all((item.service, item.first, item.middle, item.last, item.username, item.password)):
        raise VaultError("Incomplete history record. Open a copy in KeePass.")
    return item


class Vault:
    """An unlocked session, with no persistent opt-in setting or stored passphrase."""

    def __init__(self, data, password, items):
        self._data = data
        self._password = password
        self._items = items

    @staticmethod
    def exists() -> bool:
        with _guard("Cannot check the private history folder."):
            try:
                with _folder() as folder:
                    os.stat(_HISTORY, dir_fd=folder, follow_symlinks=False)
            except FileNotFoundError:
                return False
            return True

    @classmethod
    def open(cls, password: str, *, create: bool) -> "Vault":
        if create:
            with _guard("Could not create history. Check the folder or unlock existing history."):
                data = _encode(_new(password))
                _publish(_HISTORY, data)
                return cls(data, password, [])
        with _guard("Could not unlock history. Check the passphrase and the history file."):
            with _folder() as folder:
                data = _read(folder)
            db = _decode(data, password)
            return cls(data, password, [_identity(entry) for entry in db.entries])

    @property
    def closed(self) -> bool:
        return self._password is None

    def entries(self) -> list[Identity]:
        if self.closed:
            raise VaultError("History is locked.")
        return self._items[::-1]

    def _change(self, identity, remove):
        items = self.entries()
        if remove and identity not in items:
            raise VaultError("This identity is no longer saved.")
        if not remove and identity in items:
            return
        with _guard("Could not update history. Check the folder and reopen history."):
            # Stage on a new object so a failed save never changes visible state.
            db = _decode(self._data, self._password)
            if remove:
                db.delete_entry(db.entries[self._items.index(identity)])
            else:
                _append(db, identity)
            data = _encode(db)
            updated = [_identity(entry) for entry in db.entries]
            try:
                _publish(_HISTORY, data, self._data)
            except UncertainWrite:
                self.close()
                raise
            self._data, self._items = data, updated

    def add(self, identity: Identity) -> None:
        self._change(identity, remove=False)

    def remove(self, identity: Identity) -> None:
        self._change(identity, remove=True)

    def close(self) -> None:
        self._password = self._data = None
        self._items.clear()


def export_entry(identity: Identity, password: str) -> Path:
    with _guard("Could not export. Check the private PersonaForge folder."):
        db = _new(password)
        _append(db, identity)
        name = f"PersonaForge-{token_hex(6)}.kdbx"
        _publish(name, _encode(db))
        return Path.home() / _FOLDER / name
