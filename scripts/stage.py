"""Stage a reviewable native CLI layout in a NEW folder; never install globally."""
from pathlib import Path
import argparse
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {
    "codex": ("AGENTS.md", ".agents"),
    "claude": ("CLAUDE.md", ".claude"),
    "gemini": ("GEMINI.md", ".gemini"),
    "antigravity": (None, ".agents"),
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=TARGETS)
    parser.add_argument("output", type=Path, help="New directory; must not exist")
    args = parser.parse_args()
    dest = args.output.absolute()
    cfg, native = TARGETS[args.target]
    source = ROOT / "skills" / "design-craft"
    required = (source / "SKILL.md", ROOT / "handbook" / "CORE.md")
    if cfg:
        required += (ROOT / cfg,)
    if not all(p.is_file() for p in required):
        return parser.error("incomplete source package")
    if dest.exists() or dest.is_symlink():
        return parser.error("output already exists; choose a different path")
    if not dest.parent.is_dir():
        return parser.error("output parent must exist")
    if dest.resolve().is_relative_to(ROOT):
        return parser.error("output must be outside the source package")
    # Start only after all preflights. Partial output is kept for inspection on I/O failure.
    dest.mkdir(exist_ok=False)
    if cfg:
        shutil.copy2(ROOT / cfg, dest / cfg)
    shutil.copytree(ROOT / "handbook", dest / "handbook")
    shutil.copytree(source, dest / "skills" / "design-craft")
    shutil.copytree(source, dest / native / "skills" / "design-craft")
    print(dest)
    return 0

if __name__ == "__main__":
    sys.exit(main())

