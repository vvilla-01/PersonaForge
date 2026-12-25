# PersonaForge for Fedora

Fedora 44 and 45 · x86_64 · DNF5

Run this once in Bash as your regular user on a traditional Fedora installation. Compare the setup checksum with a trusted copy first.

```bash
(
  set -e
  d=$(mktemp -d)
  trap 'rm -rf -- "$d"' EXIT
  cd "$d"
  curl -qfsSLO https://raw.githubusercontent.com/vvilla-01/PersonaForge/rpm/setup.sh
  echo '224b307f0ec60c24adc5a0bdc232706c7a7002e6731ab3d9e0bcf18f8507abc0  setup.sh' | sha256sum --check -
  /usr/bin/bash -p setup.sh
)
```

[Setup](setup.sh) installs or upgrades PersonaForge and enables the signed repository for `personaforge` only. It uses sudo to import both [signing keys](keys) into RPM's system-wide trust store and install the packages. Use `--verify-only` to check the repository package without installing it.

**Previously enabled the daily timer?** Run setup again once to retire it. The old repository filter excludes the setup package.

Future updates arrive with normal Fedora updates. PersonaForge stays offline. Remove the repository with `sudo dnf5 remove personaforge-release`. Imported keys remain in the RPM database.

[Source](https://github.com/vvilla-01/PersonaForge) · [Verification](https://github.com/vvilla-01/PersonaForge/releases/latest) · [The Unlicense](LICENSE)
