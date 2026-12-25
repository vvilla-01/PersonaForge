# PersonaForge updates

Fedora 44 and 45 · x86_64 · DNF5

### Set up daily updates

Run in Bash as your regular user on a traditional Fedora installation. Check the SHA-256 against the one you received separately. This installs or upgrades PersonaForge and enables a daily update check for this app.

```bash
(
  set -e
  d=$(mktemp -d)
  trap 'rm -rf -- "$d"' EXIT
  cd "$d"
  curl -qfsSLO https://raw.githubusercontent.com/vvilla-01/PersonaForge/rpm/setup.sh
  echo '47f48df33c317178ad979dbabc39798df88431e45692708d1c0d17c12c69c3d6  setup.sh' | sha256sum --check -
  /usr/bin/bash -p setup.sh --daily
)
```

Omit `--daily` to use normal Fedora updates only. Use `--verify-only` for a read-only check of the setup package on an updated system. You can [inspect the installer](setup.sh) first.

### Check or stop the timer

```bash
systemctl list-timers personaforge-update.timer
sudo systemctl disable --now personaforge-update.timer
```

The second command stops scheduled checks. The repository remains enabled for regular DNF updates. To remove the repository configuration after disabling the timer, run `sudo dnf5 remove personaforge-release` and review the transaction. Keys previously imported into the system RPM database remain there.

### Trust

The installer checks the public key hashes and the setup RPM's checksum, detached ML-DSA-87 signature and both embedded signatures. Older Fedora 44 installations may need a Fedora update to rpm-sequoia. Setup asks for administrator access to import the two project keys into the system RPM database, install the repository package and install or update the app. RPM key trust applies system-wide. The repository filters packages to `personaforge`. The timer only runs DNF against this repository. If a new dependency is required, use a regular Fedora update.

| Key | OpenPGP fingerprint |
|---|---|
| ML-DSA-87 + Ed448 | `A0A8AE98CFDA5F3C962B109C46C3576E877734275EDC98CEBA26DA93D13967DC` |
| Ed25519 | `835007DBEF23EDA0A43484BEC3A11276AEEBFB88` |

DNF verifies repository metadata using Ed25519 and checks signed RPMs. The separate `.mldsa87` files allow independent full-file verification. DNF does not read those files. For manual verification, use the [signed release bundle](https://github.com/vvilla-01/PersonaForge/releases/latest).

[Source](https://github.com/vvilla-01/PersonaForge) · [The Unlicense](LICENSE)
