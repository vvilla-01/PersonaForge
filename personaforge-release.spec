Name:       personaforge-release
Version:    1
Release:    1
Summary:    PersonaForge update repository for Fedora
License:    Unlicense
URL:        https://github.com/vvilla-01/PersonaForge
BuildArch:  noarch
Source0:    personaforge.repo
Source1:    PersonaForge-Ed25519.asc
Source2:    PersonaForge-ML-DSA-87-Ed448.asc
Source3:    personaforge-update.service
Source4:    personaforge-update.timer
Source5:    LICENSE
Requires:   dnf5
Requires:   rpm-sequoia >= 1.10.3
Requires:   systemd

%description
DNF repository configuration and public signing certificates for
PersonaForge on Fedora. An optional systemd timer checks for updates.

%install
install -Dm0644 %{SOURCE0} %{buildroot}/etc/yum.repos.d/personaforge.repo
install -Dm0644 -t %{buildroot}/etc/pki/rpm-gpg %{SOURCE1} %{SOURCE2}
install -Dm0644 -t %{buildroot}/usr/lib/systemd/system %{SOURCE3} %{SOURCE4}
install -Dm0644 %{SOURCE5} %{buildroot}/usr/share/licenses/%{name}/LICENSE

%files
%license /usr/share/licenses/%{name}/LICENSE
%config(noreplace) /etc/yum.repos.d/personaforge.repo
/etc/pki/rpm-gpg/PersonaForge-Ed25519.asc
/etc/pki/rpm-gpg/PersonaForge-ML-DSA-87-Ed448.asc
/usr/lib/systemd/system/personaforge-update.service
/usr/lib/systemd/system/personaforge-update.timer
