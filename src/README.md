# Build PersonaForge

[Signed release and verification](https://github.com/vvilla-01/PersonaForge/releases/tag/v1.0.1-2)

Build and test as a regular user from the directory containing the Makefile.

```sh
sudo dnf install rpm-build redhat-rpm-config gcc make libselinux-devel libseccomp-devel checkpolicy policycoreutils desktop-file-utils python3-pykeepass python3-gobject python3-cairo gtk4 libadwaita
top="$PWD/rpmbuild"
mkdir -p "$top/SOURCES"
tar --transform='s,^,personaforge-1.0.1/,' -czf "$top/SOURCES/personaforge-1.0.1.tar.gz" README.md Makefile launcher.c packaging personaforge resources selinux tests -C "$(test -f LICENSE && echo . || echo ..)" LICENSE
rpmbuild --define "_topdir $top" -bb packaging/personaforge.spec
```

`make check` runs the generator, encrypted storage, clipboard, desktop-entry and syscall checks. If KeePassXC is installed it also verifies the exported fields with keepassxc-cli. With python3-setools installed, `python3 selinux/verify.py` checks the linked policy after installation. These checks complement live testing on an enforcing desktop.

With Weston installed, run the additional privacy tests on a temporary private Wayland display from the source directory.

```sh
python3 -I -B tests/gui_lifetime.py
```
