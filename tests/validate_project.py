from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
errors = []
skill_dir = ROOT / ".opencode" / "skills"
agent_dir = ROOT / ".opencode" / "agents"
command_dir = ROOT / ".opencode" / "commands"

skill_paths = list(skill_dir.rglob("SKILL.md"))
skill_names = {p.parent.name for p in skill_paths}
if len(skill_names) != len(skill_paths):
    errors.append("Duplicate skill ID (folder name) under .opencode/skills")
agent_names = {p.stem for p in agent_dir.glob("*.md")}

# Validate skill and agent metadata used by OpenCode.
for path in skill_paths:
    content = path.read_text(encoding="utf-8-sig")
    name = re.search(r"(?m)^name:\s*([^\s#]+)\s*$", content)
    if not content.startswith("---") or not re.search(r"(?m)^description:\s*\S", content):
        errors.append(f"Invalid skill frontmatter: {path.relative_to(ROOT)}")
    elif not name or name.group(1) != path.parent.name:
        errors.append(f"Skill name must match its folder: {path.relative_to(ROOT)}")

for path in agent_dir.glob("*.md"):
    content = path.read_text(encoding="utf-8-sig")
    if (not content.startswith("---")
            or not re.search(r"(?m)^description:\s*\S", content)
            or not re.search(r"(?m)^mode:\s*\S", content)):
        errors.append(f"Invalid agent frontmatter: {path.relative_to(ROOT)}")

# Check command metadata and references to local agents and skills.
for path in command_dir.glob("*.md"):
    content = path.read_text(encoding="utf-8-sig")
    if not content.startswith("---") or not re.search(r"(?m)^description:\s*\S", content):
        errors.append(f"Invalid command frontmatter: {path.relative_to(ROOT)}")

    agent = re.search(r"(?m)^agent:\s*([^\s#]+)\s*$", content)
    if agent and agent.group(1) not in agent_names:
        errors.append(
            f"Unknown agent '{agent.group(1)}' in {path.relative_to(ROOT)}"
        )

    for skill in re.findall(r"@([a-z][a-z0-9-]*)", content):
        if skill not in skill_names:
            errors.append(
                f"Unknown skill '@{skill}' in {path.relative_to(ROOT)}"
            )

# Check explicit @skill references in specialist-agent instructions too.
for path in agent_dir.glob("*.md"):
    content = path.read_text(encoding="utf-8-sig")
    for skill in re.findall(r"@([a-z][a-z0-9-]*)", content):
        if skill not in skill_names:
            errors.append(
                f"Unknown skill '@{skill}' in {path.relative_to(ROOT)}"
            )

# Keep every tutorial paired with a runnable guide and an example output.
tutorial_dir = ROOT / "tutorials"
for folder in (p for p in tutorial_dir.iterdir() if p.is_dir()):
    for filename in ("README.md", "example-output.md"):
        if not (folder / filename).is_file():
            errors.append(f"Tutorial missing {filename}: {folder.relative_to(ROOT)}")

# Check local Markdown links. Web links and in-page anchors are not filesystem paths.
markdown_link = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
for path in ROOT.rglob("*.md"):
    if ".git" in path.parts:
        continue
    content = path.read_text(encoding="utf-8-sig")
    for raw_target in markdown_link.findall(content):
        target = raw_target.strip().split()[0].strip("<>")
        parsed = urlsplit(target)
        if parsed.scheme or target.startswith("#") or not parsed.path:
            continue
        local_path = (path.parent / unquote(parsed.path)).resolve()
        if not local_path.exists():
            errors.append(
                f"Broken Markdown link '{target}' in {path.relative_to(ROOT)}"
            )

for required in (
    "README.md",
    "AGENTS.md",
    "opencode.jsonc",
    "handbook/03-models-and-providers.md",
    "docs/reproducible-workflows.md",
):
    if not (ROOT / required).is_file():
        errors.append(f"Missing {required}")

if errors:
    print("FAIL")
    print("\n".join(errors))
    raise SystemExit(1)

print("PASS: metadata, local references, tutorial pairs, and Markdown links are valid.")
