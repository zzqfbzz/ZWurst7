#!/usr/bin/env python3
"""Verify that wurst.mixins.json matches the mixin classes shipped in the jar.

Catches the failure mode where a mixin class is deleted or added without
updating the mixin config. That kind of mismatch compiles fine but crashes
Minecraft on startup with a MixinApplyError, so `./gradlew build` cannot
detect it.

Usage: verify_mixins.py <jar> [jar ...]
"""

import json
import sys
import zipfile


def check(jar):
    with zipfile.ZipFile(jar) as zf:
        entries = zf.namelist()

        if "wurst.mixins.json" not in entries:
            return [f"{jar}: wurst.mixins.json not found in jar"]

        # Inner classes (FooMixin$1) are not registered separately.
        classes = {n for n in entries if n.endswith(".class") and "$" not in n}

        cfg = json.loads(zf.read("wurst.mixins.json").decode("utf-8"))
        pkg = cfg["package"].replace(".", "/")

        declared = []
        for key in ("mixins", "client", "server"):
            declared.extend(cfg.get(key, []))

        expected = {f"{pkg}/{name.replace('.', '/')}.class" for name in declared}
        present = {n for n in classes if n.startswith(pkg + "/")}

        missing = sorted(expected - present)
        unregistered = sorted(present - expected)

        print(f"{jar}")
        print(f"  package   : {cfg['package']}")
        print(f"  declared  : {len(expected)}")
        print(f"  present   : {len(present)}")

        for name in missing:
            print(f"  [MISSING] {name}  (declared in wurst.mixins.json, absent from jar)")
        for name in unregistered:
            print(f"  [UNREGISTERED] {name}  (present in jar, not declared)")

        return missing + unregistered


def main(argv):
    if not argv:
        print("usage: verify_mixins.py <jar> [jar ...]", file=sys.stderr)
        return 2

    errors = []
    for jar in argv:
        errors.extend(check(jar))

    print()
    if errors:
        print(f"Mixin registration is inconsistent ({len(errors)} problem(s)).")
        print("Minecraft would crash on startup with a MixinApplyError.")
        print("Update wurst.mixins.json and the mixin sources together.")
        return 1

    print("Mixin registration OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
