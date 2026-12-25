# Build PersonaForge

[Signed release and verification](https://github.com/vvilla-01/PersonaForge/releases/tag/v1.1.1)

Build and test as a regular user from the directory containing the Makefile.

```sh
sudo dnf install rpm-build redhat-rpm-config gcc make libselinux-devel libseccomp-devel checkpolicy policycoreutils desktop-file-utils python3-pykeepass python3-gobject python3-cairo gtk4 libadwaita
top="$PWD/rpmbuild"
mkdir -p "$top/SOURCES"
tar --transform='s,^,personaforge-1.1.1/,' -czf "$top/SOURCES/personaforge-1.1.1.tar.gz" README.md Makefile launcher.c plasma.c packaging personaforge resources selinux tests -C "$(test -f LICENSE && echo . || echo ..)" LICENSE
rpmbuild --define "_topdir $top" -bb packaging/personaforge.spec
```

`make check` runs the generator, encrypted storage, clipboard, desktop-entry and syscall checks. If KeePassXC is installed it also verifies the exported fields with keepassxc-cli. With python3-setools installed, `python3 selinux/verify.py` checks the linked policy after installation. These checks complement live testing on an enforcing desktop.

With Weston installed, run the additional privacy tests on a temporary private Wayland display from the source directory.

```sh
python3 -I -B tests/gui_lifetime.py
```

## Check SELinux confinement

The desktop shortcut starts a small settings reader in `personaforge_theme_t`. It can read user configuration and passes a light or dark preference to the main program. The main program runs in `personaforge_t` and cannot open those files. Both executables check their own domain, global enforcement and per-domain enforcement before processing data. Directly launching `/usr/bin/personaforge` skips the preference reader.

Keep the verified `selinux/personaforge.te` next to `selinux/verify.py`. After installation, run the following as your normal desktop user.

```sh
getenforce
ls -Z /usr/libexec/personaforge-plasma /usr/bin/personaforge
python3 -I -B selinux/verify.py
ps -C personaforge -o label,pid,comm
```

Expect `Enforcing`, executable types `personaforge_theme_exec_t` and `personaforge_exec_t`, and an open window running under `personaforge_t`. The script compares the linked policy on disk with the release's grants and transitions, including the named data directory and private shared memory. It rejects permissive domains, added attributes and conditional grants. Live enforcement and file labels are separate checks. Keep SELinux enabled and investigate mismatches before using the app.
