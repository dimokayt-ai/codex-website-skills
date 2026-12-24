from pathlib import Path
import os
import shutil

root = Path(__file__).resolve().parent
home = Path.home()
codex_home = Path(os.environ.get("CODEX_HOME", str(home / ".codex")))
skills_home = home / ".agents" / "skills"
skills_home.mkdir(parents=True, exist_ok=True)
for source in sorted((root / ".agents" / "skills").iterdir()):
    if not (source / "SKILL.md").is_file():
        continue
    target = skills_home / source.name
    if target.exists():
        print(f"Preserved existing skill: {source.name}")
    else:
        shutil.copytree(source, target)
        print(f"Installed skill: {source.name}")

codex_home.mkdir(parents=True, exist_ok=True)
target = codex_home / "AGENTS.md"
workflow = (root / "AGENTS.md").read_text(encoding="utf-8-sig")
existing = target.read_text(encoding="utf-8-sig") if target.exists() else ""
if "# Website creation workflow" not in existing:
    target.write_text(existing.rstrip() + ("\n\n" if existing.strip() else "") + workflow, encoding="utf-8")
    print(f"Added website workflow: {target}")
else:
    print(f"Preserved existing website workflow: {target}")