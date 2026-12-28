"""Check that plugin manifests and skills are well formed. Standard library only."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
LINK = re.compile(r"\]\((?!https?:|mailto:|#)([^)#\s]+)")
MAX_DESCRIPTION = 1024


def load(path, root, errors):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        errors.append(f"{path.relative_to(root).as_posix()}: {exc}")
        return {}
    return data if isinstance(data, dict) else {}


def check_skill(path, root):
    where = path.relative_to(root).as_posix()
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER.match(text)
    if not match:
        return [f"{where}: missing frontmatter"]
    pairs = (line.partition(":") for line in match.group(1).splitlines())
    fields = {key.strip(): value.strip() for key, _, value in pairs}
    errors = []
    if fields.get("name") != path.parent.name:
        errors.append(f"{where}: name must be '{path.parent.name}'")
    if not 0 < len(fields.get("description", "")) <= MAX_DESCRIPTION:
        errors.append(f"{where}: description must have 1 to {MAX_DESCRIPTION} characters")
    for link in LINK.findall(text):
        if not (path.parent / link).exists():
            errors.append(f"{where}: broken link {link}")
    return errors


def check(root):
    errors = []
    listed = set()
    marketplace = load(root / ".claude-plugin" / "marketplace.json", root, errors)
    for entry in marketplace.get("plugins", []):
        folder = root / entry["source"]
        listed.add(folder.resolve())
        manifest = load(folder / ".claude-plugin" / "plugin.json", root, errors)
        if manifest and manifest.get("name") != entry["name"]:
            errors.append(f"{entry['source']}: plugin.json name must be '{entry['name']}'")
    for folder in sorted((root / "plugins").iterdir()):
        if folder.is_dir() and folder.resolve() not in listed:
            errors.append(f"plugins/{folder.name}: not listed in marketplace.json")
    for folder in sorted(root.glob("plugins/*/skills/*")):
        if folder.is_dir() and not (folder / "SKILL.md").is_file():
            errors.append(f"{folder.relative_to(root).as_posix()}: missing SKILL.md")
    ticket_rules = {}
    for skill in sorted(root.glob("plugins/*/skills/*/SKILL.md")):
        errors += check_skill(skill, root)
        _, found, rules = skill.read_text(encoding="utf-8").partition("\n## Local tickets\n")
        if found:
            ticket_rules[skill.relative_to(root).as_posix()] = rules
    # Each skill carries its own copy, because reading a separate file needs permission.
    if len(set(ticket_rules.values())) > 1:
        errors.append(f"'Local tickets' must be identical in: {', '.join(ticket_rules)}")
    return errors


if __name__ == "__main__":
    problems = check(ROOT)
    for problem in problems:
        print(problem)
    print("structure: failed" if problems else "structure: ok")
    sys.exit(1 if problems else 0)
