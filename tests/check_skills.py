"""Check every skill in this repository.

    python tests/check_skills.py            # offline checks
    python tests/check_skills.py --online   # also check each pinned release tag exists

Exit code 0 when everything passes, 1 otherwise. Needs only Python 3.10+ (and Git for --online).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
CLONE_RE = re.compile(r"git clone --branch (v\d+\.\d+\.\d+) --depth 1 (https://github\.com/[\w.-]+/[\w.-]+\.git)")
PIN_RE = re.compile(r"\]\((https://github\.com/[\w.-]+/[\w.-]+)\) \*\*(v\d+\.\d+\.\d+)\*\*")
NEEDED_SECTIONS = ["## Rules", "## How to report"]
MAX_LINES = 500

problems = []


def fail(msg):
    problems.append(msg)


def frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        return None
    meta = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep:
            return None
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        meta[key.strip()] = value
    return meta


def check_skill(folder):
    f = folder / "SKILL.md"
    if not f.is_file():
        fail(f"{folder.name}: no SKILL.md")
        return None
    text = f.read_text(encoding="utf-8")
    meta = frontmatter(text)
    if meta is None:
        fail(f"{folder.name}: SKILL.md has no valid frontmatter")
        return None
    name, desc = meta.get("name", ""), meta.get("description", "")
    if name != folder.name:
        fail(f"{folder.name}: name '{name}' does not match the folder")
    if not NAME_RE.match(name) or len(name) > 64:
        fail(f"{folder.name}: name must be lowercase words joined by hyphens, at most 64 characters")
    if not desc:
        fail(f"{folder.name}: no description")
    elif len(desc) > 1024:
        fail(f"{folder.name}: description is {len(desc)} characters (at most 1024)")
    if "<" in desc or ">" in desc:
        fail(f"{folder.name}: description must not contain < or >")
    for section in NEEDED_SECTIONS:
        if section not in text:
            fail(f"{folder.name}: missing section '{section}'")
    if len(text.splitlines()) > MAX_LINES:
        fail(f"{folder.name}: longer than {MAX_LINES} lines")

    pins = PIN_RE.findall(text)
    clones = CLONE_RE.findall(text)
    if len(pins) != 1:
        fail(f"{folder.name}: expected one pinned tool line like [Tool](https://github.com/owner/repo) **v1.0.0**")
        return None
    repo, version = pins[0]
    for tag, url in clones:
        if tag != version or url != repo + ".git":
            fail(f"{folder.name}: clone command ({tag} {url}) does not match the pinned {repo} {version}")
    return repo, version


def check_plugin(names):
    try:
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        fail(f"plugin files: {type(e).__name__}")
        return
    entries = [p for p in market.get("plugins", []) if p.get("name") == plugin.get("name")]
    if len(entries) != 1:
        fail("marketplace.json must list plugin.json's plugin once")
    else:
        if entries[0].get("source") != "./":
            fail("marketplace.json: the plugin's source must be ./")
        if entries[0].get("version") != plugin.get("version"):
            fail("marketplace.json and plugin.json give different versions")
        for n in names:
            if n not in entries[0].get("description", ""):
                fail(f"marketplace.json description does not name skill {n}")
    if not re.match(r"^\d+\.\d+\.\d+$", plugin.get("version", "")):
        fail("plugin.json: version must be X.Y.Z")
    readme = (ROOT / "README.md").read_text(encoding="utf-8") if (ROOT / "README.md").is_file() else ""
    for n in names:
        if f"`{n}`" not in readme:
            fail(f"README.md does not list skill `{n}`")


def check_online(pins):
    for (repo, version) in sorted(set(pins)):
        try:
            out = subprocess.run(["git", "ls-remote", "--tags", repo + ".git", f"refs/tags/{version}"],
                                 capture_output=True, text=True, timeout=60)
        except (OSError, subprocess.TimeoutExpired) as e:
            fail(f"{repo}: could not check tags ({type(e).__name__})")
            continue
        if out.returncode != 0 or f"refs/tags/{version}" not in out.stdout:
            fail(f"{repo}: release tag {version} not found")
        else:
            print(f"  tag ok: {repo} {version}")


def main():
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    if not folders:
        fail("no skills found")
    pins = []
    for folder in folders:
        pin = check_skill(folder)
        if pin:
            pins.append(pin)
    names = [p.name for p in folders]
    check_plugin(names)
    if "--online" in sys.argv[1:]:
        check_online(pins)
    for p in problems:
        print("FAIL", p)
    print(f"{len(folders)} skills checked, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
