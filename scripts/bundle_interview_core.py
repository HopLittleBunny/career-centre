#!/usr/bin/env python3
"""Bundle the provider-free Interview Studio runtime into the two skill packages."""
from __future__ import annotations
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = ["core/__init__.py", "core/engine.py", "core/cli.py", "core/requirements.txt",
         "schemas/plan.schema.json", "schemas/session.schema.json", "schemas/career_passport_v4.schema.json"]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--personal-skill", type=Path)
    args = parser.parse_args()
    targets = [ROOT / "plugins/career-command-centre/skills/career-command-centre",
               ROOT / "plugins/claude-career-centre/skills/career-centre"]
    if args.personal_skill:
        targets.append(args.personal_skill.resolve())
    source = ROOT / "interview-studio"
    manifest = {p: hashlib.sha256((source / p).read_bytes()).hexdigest() for p in FILES}
    failures = []
    for skill in targets:
        if not (skill / "SKILL.md").is_file():
            raise SystemExit(f"Not a skill directory: {skill}")
        dest = skill / "scripts/interview_studio"
        for relative in FILES:
            target = dest / relative
            if args.check:
                if not target.is_file() or hashlib.sha256(target.read_bytes()).hexdigest() != manifest[relative]:
                    failures.append(str(target))
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source / relative, target)
        if not args.check:
            (dest / "bundle_manifest.json").write_text(json.dumps({"version":"1.0","files":manifest},indent=2)+"\n",encoding="utf-8")
    if failures:
        raise SystemExit("Bundle drift:\n" + "\n".join(failures))
    print(f"{'Verified' if args.check else 'Bundled'} {len(FILES)} runtime files in {len(targets)} skill packages.")

if __name__ == "__main__":
    main()
