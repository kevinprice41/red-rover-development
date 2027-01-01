"""Manage only Red Rover links pointing at this checkout."""

import argparse
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".cursor/skills"
COMMANDS = ROOT / ".cursor/commands"
HOSTS = ("cursor", "codex", "claude")
REQUIRED = {
    "red-rover-design",
    "red-rover-grill-design",
    "red-rover-plan",
    "red-rover-implement",
    "red-rover-grill",
    "red-rover-docs",
    "red-rover-pr",
    "red-rover-fix-bug",
}


def sources():
    skills = sorted(SKILLS.glob("red-rover-*"))
    commands = sorted(COMMANDS.glob("*.md"))
    return skills, commands


def validate(skills, commands, hosts):
    missing = REQUIRED.difference(folder.name for folder in skills)
    if missing:
        raise ValueError(f"Missing skill sources: {sorted(missing)}")
    if "cursor" in hosts and not commands:
        raise ValueError("Missing Cursor command sources")
    for folder in skills:
        text = (folder / "SKILL.md").read_text(encoding="utf-8")
        if f"name: {folder.name}" not in text.splitlines():
            raise ValueError(f"Skill name differs from its directory: {folder}")
        refs = re.findall(r"\]\((references/[^)]+)\)", text)
        if not refs or any(not (folder / ref).is_file() for ref in refs):
            raise ValueError(f"Missing standard references in {folder}")
    if "cursor" in hosts:
        for command in commands:
            if not command.is_file():
                raise ValueError(f"Missing command source: {command}")


def layout(home, hosts, skills, commands):
    """Include names of retired items even when every source has gone."""
    wanted, retired = {}, []
    if "cursor" in hosts:
        wanted[home / ".cursor/skills/red-rover"] = SKILLS
    for host, folder, source, entries, pattern in (
        ("cursor", ".cursor/commands", COMMANDS, commands, "*.md"),
        ("codex", ".agents/skills", SKILLS, skills, "red-rover-*"),
        ("claude", ".claude/skills", SKILLS, skills, "red-rover-*"),
    ):
        if host not in hosts:
            continue
        dest = home / folder
        for entry in entries:
            wanted[dest / entry.name] = entry
        if dest.exists():
            for link in sorted(dest.iterdir()):
                target = source / link.name
                if link not in wanted and link.match(pattern) and matches(link, target):
                    retired.append((link, target))
    return wanted, retired


def matches(link, target):
    # Compare literally, even when a removed command left a dangling link.
    return link.is_symlink() and os.readlink(link) == str(target)


def apply(add, remove):
    """Undo completed link operations on a filesystem failure."""
    created, removed = [], []
    try:
        for link, target in add:
            link.parent.mkdir(parents=True, exist_ok=True)
            link.symlink_to(target)
            created.append((link, target))
        for link, target in remove:
            if not matches(link, target):
                raise OSError(f"Link changed during update: {link}")
            link.unlink()
            removed.append((link, target))
    except (OSError, KeyboardInterrupt):
        for link, target in reversed(removed):
            try:
                link.symlink_to(target)
            except OSError as error:
                print(f"Could not restore {link}: {error}", file=sys.stderr)
        for link, target in reversed(created):
            try:
                if matches(link, target):
                    link.unlink()
            except OSError as error:
                print(f"Could not roll back {link}: {error}", file=sys.stderr)
        raise


def main(action, argv):
    parser = argparse.ArgumentParser(
        prog=f"./scripts/{action}.sh", description=__doc__, allow_abbrev=False
    )
    parser.add_argument("--host", choices=(*HOSTS, "all"), default="cursor",
                        help="Select a client (default: cursor)")
    if action not in ("setup", "uninstall"):
        parser.error("Use setup.sh or uninstall.sh")
    uninstall = action == "uninstall"
    if not uninstall:
        parser.add_argument("--check", action="store_true", help="Report drift without writing")
    args = parser.parse_args(argv)
    hosts = HOSTS if args.host == "all" else (args.host,)
    home = Path.home()
    skills, commands = sources()
    if not uninstall:
        validate(skills, commands, hosts)
    wanted, stale = layout(home, hosts, skills, commands)
    missing, installed, conflicts = [], [], []
    for link, target in wanted.items():
        if matches(link, target):
            installed.append((link, target))
        elif link.is_symlink() or link.exists():
            conflicts.append(link)
            print(f"Conflict, left untouched: {link} (expected {target})", file=sys.stderr)
        else:
            missing.append((link, target))
    if uninstall:
        apply([], installed + stale)
        print(f"Removed {len(installed) + len(stale)} Red Rover links.")
        return int(bool(conflicts))
    if args.check:
        for link, target in missing:
            print(f"Missing: {link} -> {target}")
        for link, _ in stale:
            print(f"Retired: {link}")
        if conflicts or missing or stale:
            print(f"Resolve conflicts, then run ./scripts/setup.sh --host {args.host}", file=sys.stderr)
            return 1
    elif conflicts:
        return 1
    else:
        apply(missing, stale)
        print(f"Created {len(missing)} links and retired {len(stale)}.")
    print(f"Ready: {len(wanted)} Red Rover links for {args.host}.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "", sys.argv[2:]))
    except (OSError, ValueError) as error:
        sys.exit(f"error: {error}")
