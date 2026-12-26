Name:           personaforge
Version:        1.3.8
Release:        1%{?dist}
Summary:        Local identity and password generator with encrypted KeePass export
# The code is Unlicense. Reference data credits are in README.md.
License:        Unlicense AND CC-BY-4.0 AND OGL-UK-3.0 AND etalab-2.0
Source0:        %{name}-%{version}.tar.gz
ExclusiveArch:  x86_64 aarch64

BuildRequires:  gcc, make, libselinux-devel, libseccomp-devel
BuildRequires:  checkpolicy, policycoreutils, desktop-file-utils
BuildRequires:  python3, python3-pykeepass
BuildRequires:  python3-gobject, python3-cairo, gtk4, libadwaita
Requires:       python3 >= 3.14
Requires:       python3-libs, python3-pykeepass, python3-gobject, python3-cairo
Requires:       gtk4, libadwaita, adwaita-icon-theme
Requires:       selinux-policy-targeted, policycoreutils
Requires(post): policycoreutils, selinux-policy-targeted
Requires(postun): policycoreutils

%description
Native GTK4 identity generator for Fedora Wayland desktops. Service-labelled
accounts can be saved explicitly in a local encrypted KDBX history or exported
one at a time. Requires enforcing SELinux. No network backend or online services.

%prep
%autosetup

%build
%set_build_flags
%make_build

%install
%make_install

%check
%set_build_flags
make check

%post
/usr/sbin/semodule -s targeted -X 200 -i %{_datadir}/selinux/packages/targeted/%{name}.pp || exit 1
/usr/sbin/restorecon -F %{_bindir}/%{name} %{_libexecdir}/%{name}-plasma || exit 1

%postun
if [ "$1" -eq 0 ]; then
    /usr/sbin/semodule -s targeted -X 200 -r %{name}
fi

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_libexecdir}/%{name}-plasma
%{_datadir}/personaforge/
%{_datadir}/applications/personaforge.desktop
%{_datadir}/icons/hicolor/scalable/apps/personaforge.svg
%{_datadir}/selinux/packages/targeted/personaforge.pp

%changelog
* Sat Dec 26 2026 PersonaForge - 1.3.8-1
- Add ten ways to combine profile details in new and refreshed usernames

* Sat Dec 26 2026 PersonaForge - 1.3.7-1
- Include selected name prefixes, family suffixes and additional profile details in usernames
- Match geographic codes to the region or country used in a username

* Sat Dec 26 2026 PersonaForge - 1.3.6-1
- Add education level and field of study words to new and refreshed usernames

* Sat Dec 26 2026 PersonaForge - 1.3.5-1
- Add optional profession words to new and refreshed usernames for all 231 jobs

* Sat Dec 26 2026 PersonaForge - 1.3.4-1
- Expand to 231 professions with age-specific education paths and related pastimes
- Match doctoral titles to both profession and degree

* Sat Dec 26 2026 PersonaForge - 1.3.3-1
- Expand to 204 hobbies and 204 interests with related username and career choices
- Randomize letter case in Canadian and UK postcode suffixes in usernames
- Preserve the original postal fields and existing saved usernames

* Sat Dec 26 2026 PersonaForge - 1.3.2-1
- Include full Canadian and UK postal codes without spaces in username suggestions
- Recognize alphanumeric postal suffixes when refreshing usernames

* Sat Dec 26 2026 PersonaForge - 1.3.1-1
- Use full Canadian and UK postal codes with local geographic phone prefixes
- Preserve the original postal area labels in older encrypted entries

* Sat Dec 26 2026 PersonaForge - 1.3.0-1
- Expand birthplaces in nine countries and match postal and telephone codes locally
- Select region-specific names only for matching cities and countries

* Sat Dec 26 2026 PersonaForge - 1.2.0-1
- Expand US locations nationwide and select telephone area codes by city, state and ZIP
- Include the District of Columbia in location and birth-name tables

* Fri Dec 25 2026 PersonaForge - 1.1.4-1
- Show postal codes with both locations and reuse the selected ZIP in usernames
- Expand residential ZIP coverage and keep postal fields in encrypted accounts

* Fri Dec 25 2026 PersonaForge - 1.1.3-1
- Offer local ZIP codes in generated usernames using offline city and state tables.

* Fri Dec 25 2026 PersonaForge - 1.1.2-1
- Choose names by birthplace and generation, add careers, education, titles and suffixes.

* Fri Dec 25 2026 PersonaForge - 1.1.1-1
- Add pronouns to profiles, history, copied identities and KeePass exports
- Use more distinctive usernames with optional local phone area codes
- Use a compact fixed window with a fingerprint ornament

* Fri Dec 25 2026 PersonaForge - 1.1.0-1
- Add gender, locations, hobbies and interests to profiles and encrypted exports
- Vary usernames, generate 32-character passwords, refresh draft credentials
- Follow Plasma colors at startup and keep the compact layout
- Confine the Plasma preference reader in a separate enforcing SELinux domain

* Fri Dec 25 2026 PersonaForge - 1.0.1-2
- Release under the Unlicense and install the license text.

* Fri Dec 25 2026 PersonaForge - 1.0.1-1
- Enforce idle expiry on input and focus changes, release old dialog data
- Retry clipboard clearing, disable KDBX Auto-Type, handle uncertain commits
- Restrict process controls after startup

* Fri Dec 25 2026 PersonaForge - 1.0.0-1
- Initial local Fedora release
