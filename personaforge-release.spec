Name:       personaforge-release
Version:    1
Release:    2
Summary:    PersonaForge update repository for Fedora
License:    Unlicense
URL:        https://github.com/vvilla-01/PersonaForge
BuildArch:  noarch
Source0:    personaforge.repo
Source1:    PersonaForge-Ed25519.asc
Source2:    PersonaForge-ML-DSA-87-Ed448.asc
Source3:    LICENSE
Requires:   dnf5
Requires:   rpm-sequoia >= 1.10.3
Requires(pre): /usr/bin/systemctl

%description
DNF repository configuration and public signing certificates for
PersonaForge on Fedora. Updates use the regular Fedora update process.

%install
install -Dm0644 %{SOURCE0} %{buildroot}/etc/yum.repos.d/personaforge.repo
install -Dm0644 -t %{buildroot}/etc/pki/rpm-gpg %{SOURCE1} %{SOURCE2}
install -Dm0644 %{SOURCE3} %{buildroot}/usr/share/licenses/%{name}/LICENSE

%pre
# Only 1-1 shipped these units. Retire the timer while its file still exists.
# Leave an in-progress DNF transaction alone. RPM removes both unit files.
if [ "$1" -gt 1 ] && [ -f /usr/lib/systemd/system/personaforge-update.timer ]; then
    if [ -d /run/systemd/system ]; then
        /usr/bin/systemctl disable --now personaforge-update.timer || exit 1
    else
        /usr/bin/systemctl --root=/ disable personaforge-update.timer || exit 1
    fi
fi

%files
%license /usr/share/licenses/%{name}/LICENSE
%config(noreplace) /etc/yum.repos.d/personaforge.repo
/etc/pki/rpm-gpg/PersonaForge-Ed25519.asc
/etc/pki/rpm-gpg/PersonaForge-ML-DSA-87-Ed448.asc
