#!/usr/bin/bash
# SPDX-License-Identifier: Unlicense
# Run as your desktop user. Check the SHA-256 of this file before running.
set -euo pipefail
export PATH=/usr/bin:/bin LC_ALL=C
unset CDPATH BASH_ENV ENV RPM_CONFIGDIR RPM_MACROFILES OPENSSL_CONF OPENSSL_MODULES
umask 077
fail() { printf '%s\n' "$*" >&2; exit 1; }
mode=${1:-install}
case "$mode" in
    --daily|--verify-only|install) ;;
    *) fail "Use setup.sh [--daily | --verify-only]" ;;
esac
(( $# <= 1 )) || fail 'Too many arguments.'
[[ $(uname -m) == x86_64 ]] || fail 'This release requires x86_64.'
. /etc/os-release
[[ $ID == fedora && ( $VERSION_ID == 44 || $VERSION_ID == 45 ) ]] || fail 'Use Fedora 44 or 45.'
[[ ! -e /run/ostree-booted ]] || fail 'This setup requires a traditional DNF-based Fedora installation.'
for cmd in dnf5 rpm rpmkeys openssl curl sha256sum grep mktemp; do
    command -v "$cmd" >/dev/null || fail "Missing $cmd."
done
if [[ $mode != --verify-only ]]; then
    (( EUID != 0 )) || fail 'Run as your regular user. Setup uses sudo only for system changes.'
    command -v sudo >/dev/null || fail 'This setup needs sudo.'
fi
root=https://raw.githubusercontent.com/vvilla-01/PersonaForge/rpm
file=personaforge-release-1-1.noarch.rpm
ed=PersonaForge-Ed25519.asc
hybrid=PersonaForge-ML-DSA-87-Ed448.asc
pq=PersonaForge-ML-DSA-87.pem
tmp=$(mktemp -d /tmp/personaforge-setup.XXXXXXXXXX)
trap 'rm -rf -- "$tmp"' EXIT
cd "$tmp"
for item in "keys/$ed" "keys/$hybrid" "keys/$pq" "$file" "$file.mldsa87"; do
    curl -q --location --proto-redir '=https' --proto '=https' --fail --silent --show-error --max-filesize 1048576 \
        --retry 2 --max-time 60 -o "${item##*/}" "$root/$item"
done
sha256sum --strict --check - <<'HASHES'
5f238f253a5078ec68e7a0e2a40e3dfd8524fbc6cf0b46020f6489d59c7fde7a  PersonaForge-ML-DSA-87.pem
24f1151580b5e5392e1ab586a2121b2908460a495cb5e457e89045d536bc0234  PersonaForge-Ed25519.asc
025e2d33b9cac5ed4ae3813a8dc786d26552157e77db89e3fecaefd998e2f702  PersonaForge-ML-DSA-87-Ed448.asc
7f7214447f70fdf3cef8d233e8c5479a937958c32d18e14025dc6a0b7260ab58  personaforge-release-1-1.noarch.rpm
HASHES
openssl pkeyutl -verify -rawin -pubin -inkey "$pq" -in "$file" -sigfile "$file.mldsa87"
backend_ready() {
    local version
    version=$(rpm -q --qf '%{VERSION}' rpm-sequoia.x86_64) || return 1
    printf '%s\n' 1.10.3 "$version" | sort -VC
}
if ! backend_ready; then
    [[ $mode != --verify-only ]] || fail 'Update rpm-sequoia using Fedora before verifying the embedded signatures.'
    sudo dnf5 --refresh --repo=fedora --repo=updates upgrade rpm-sequoia
    backend_ready || fail 'Update rpm-sequoia to 1.10.3 or later first.'
fi
mkdir db
keys=(rpmkeys --dbpath "$tmp/db" --define '_keyring rpmdb' --define '_pkgverify_level all')
"${keys[@]}" --import "$hybrid" "$ed"
"${keys[@]}" --checksig --verbose "$file" >result
grep -Fq 'ML-DSA-87+Ed448/SHA512 signature, key fingerprint: a0a8ae98cfda5f3c962b109c46c3576e877734275edc98ceba26da93d13967dc: OK' result
grep -Fq 'EdDSA/SHA512 signature, key fingerprint: 835007dbef23eda0a43484bec3a11276aeebfb88: OK' result
grep -Fq 'Header SHA256 digest: OK' result
grep -Fq 'Payload SHA256 digest: OK' result
cat result
echo 'Verified the PersonaForge repository package and public keys.'
if [[ $mode == --verify-only ]]; then exit 0; fi
echo 'Enrolling both displayed PersonaForge signing keys in the system RPM database.'
sudo rpmkeys --import "$tmp/$hybrid" "$tmp/$ed"
sudo dnf5 --setopt=localpkg_gpgcheck=1 install "$tmp/$file"
rpm -q --quiet personaforge-release || fail 'Repository installation did not complete.'
action=install
if rpm -q --quiet personaforge; then action=upgrade; fi
sudo dnf5 --refresh --setopt=personaforge.skip_if_unavailable=0 "$action" --from-repo=personaforge personaforge
rpm -q personaforge
if [[ $mode == --daily ]]; then
    sudo systemctl daemon-reload
    sudo systemctl enable --now personaforge-update.timer
    systemctl is-active --quiet personaforge-update.timer
    echo 'Daily PersonaForge updates are enabled.'
fi
