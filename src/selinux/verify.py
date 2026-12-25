"""Audit a linked Fedora policy using python3-setools. No privileges needed."""

from pathlib import Path
import sys

import setools


def check(path):
    policy = setools.SELinuxPolicy(path)
    name = "personaforge_t"
    if policy.lookup_type(name).ispermissive:
        raise SystemExit("PersonaForge is permissive.")
    if not any(setools.TERuleQuery(
        policy, ruletype=["type_transition"], source="unconfined_t",
        target="personaforge_exec_t", tclass=["process"], default=name
    ).results()):
        raise SystemExit("Missing desktop launch transition.")
    # Match indirect grants through attributes and all conditional branches.
    for rule in setools.TERuleQuery(policy, ruletype=["allow"], source=name).results():
        kind = str(rule.tclass)
        if ((kind.endswith("socket") and kind != "unix_stream_socket")
                or kind == "dbus"
                or kind == "process" and rule.perms & {"transition", "dyntransition", "ptrace", "execmem"}
                or kind == "file" and "execute_no_trans" in rule.perms
                or kind == "file" and "entrypoint" in rule.perms and str(rule.target) != "personaforge_exec_t"):
            raise SystemExit(f"Unexpected permission in {path} — {rule}")
    print(f"{path} passed")


if __name__ == "__main__":
    policies = sys.argv[1:] or sorted(Path("/etc/selinux/targeted/policy").glob("policy.[0-9]*"))
    if not policies:
        raise SystemExit("Pass the path to a linked Fedora SELinux policy.")
    for filename in policies:
        check(str(filename))
