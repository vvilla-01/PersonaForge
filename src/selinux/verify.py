"""Audit a linked targeted policy against this release's reviewed TE source."""

from pathlib import Path
import re
import sys

import setools


APP = "personaforge_t"
THEME = "personaforge_theme_t"
DOMAINS = {APP, THEME}
TRANSITIONS = {
    ("unconfined_t", "personaforge_theme_exec_t", "process", THEME, ""),
    ("unconfined_t", "personaforge_exec_t", "process", APP, ""),
    (THEME, "personaforge_exec_t", "process", APP, ""),
    (APP, "tmpfs_t", "file", "personaforge_shm_t", ""),
    (APP, "data_home_t", "dir", "personaforge_data_t", "personaforge"),
}


def reviewed_grants():
    # The module deliberately uses only single-line explicit allow statements
    # with simple sets. Fail closed if its grammar changes. Keep this file and
    # the .te file together in a trusted, verified copy of the release.
    group = r"(\w+|\{[\w ]+\})"
    pattern = re.compile(rf"allow {group} {group}:(\w+) {group};")
    grants = set()
    for line in Path(__file__).with_name("personaforge.te").read_text().splitlines():
        line = line.partition("#")[0].strip()
        if not line.startswith("allow"):
            continue
        match = pattern.fullmatch(line)
        if not match:
            raise SystemExit(f"Unrecognized rule in reference policy — {line}")
        sources, targets, kind, perms = match.groups()
        for src in sources.strip("{}").split():
            for dst in targets.strip("{}").split():
                dst = src if dst == "self" else dst
                if src in DOMAINS or dst in DOMAINS:
                    grants.update((src, dst, kind, p) for p in perms.strip("{}").split())
    return grants


def check(path):
    policy = setools.SELinuxPolicy(path)
    domains = {policy.lookup_type(name) for name in DOMAINS}
    for domain in domains:
        if domain.ispermissive:
            raise SystemExit(f"{domain} is permissive.")
        # Adding e.g. Fedora's domain attribute can implicitly grant access to
        # other services. Require direct rules for both confined processes.
        if list(domain.attributes()):
            raise SystemExit(f"{domain} inherits permissions through attributes.")

    expected = reviewed_grants()
    actual, transitions = set(), set()
    for rule in policy.terules():
        op = str(rule.ruletype)
        if rule.source not in domains and rule.target not in domains:
            if op != "type_transition" or rule.default not in domains:
                continue
        if op in {"dontaudit", "auditallow", "dontauditxperm", "auditallowxperm"}:
            continue
        # Even a conditional that happens to be off today can change later.
        try:
            condition = rule.conditional
        except setools.exception.RuleNotConditional:
            pass
        else:
            raise SystemExit(f"Unexpected conditional {condition} — {rule}")
        triple = (str(rule.source), str(rule.target), str(rule.tclass))
        if op == "type_transition":
            try:
                filename = rule.filename
            except setools.exception.TERuleNoFilename:
                filename = ""
            transitions.add((*triple, str(rule.default), filename or ""))
        elif op == "allow":
            actual.update((*triple, perm) for perm in rule.perms)
        else:
            raise SystemExit(f"Unexpected rule — {rule}")

    for label, wanted, found in (("grant", expected, actual),
                                 ("transition", TRANSITIONS, transitions)):
        if found - wanted:
            raise SystemExit(f"Unexpected SELinux {label} — {sorted(found - wanted)[0]}")
        if wanted - found:
            raise SystemExit(f"Missing SELinux {label} — {sorted(wanted - found)[0]}")
    print(f"{path} passed. Both domains, {len(actual)} permissions and "
          f"{len(transitions)} transitions match.")


if __name__ == "__main__":
    policies = sys.argv[1:] or sorted(Path("/etc/selinux/targeted/policy").glob("policy.[0-9]*"))
    if not policies:
        raise SystemExit("Pass the path to a linked Fedora SELinux policy.")
    for filename in policies:
        check(str(filename))
