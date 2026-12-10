"""Verify the package, adapters, link graph and local staging. No network/API."""
from __future__ import annotations
from pathlib import Path
import hashlib
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "design-craft"
ENTRY = ("AGENTS.md", "CLAUDE.md", "GEMINI.md")

def read(p):
    return p.read_text(encoding="utf-8")

def check_links(root):
    files = list(root.rglob("*.md"))
    count = 0
    for p in files:
        for link in re.findall(r"\]\(([^)]+)\)", read(p)):
            if re.match(r"^(https?://|mailto:|#)", link):
                continue
            relative = link.split("#", 1)[0]
            q = (p.parent / relative).resolve()
            assert q.is_relative_to(root.resolve()) and q.is_file(), (p.name, link)
            count += 1
    return len(files), count

def digest_tree(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file()}

def main():
    head = read(SKILL / "SKILL.md")
    assert head.startswith("---\n")
    fm = head.split("---", 2)[1]
    value = re.search(r"(?m)^name:\s*([a-z0-9-]{1,64})$", fm)
    assert value and value.group(1) == SKILL.name
    description = re.search(r'(?m)^description: "(.*)"$', fm)
    assert description and 0 < len(description.group(1)) <= 1024
    assert len(head.splitlines()) < 130, "route references instead of inflating entry point"
    for name in ENTRY:
        s = read(ROOT / name)
        assert "handbook/CORE.md" in s and "skills/design-craft/SKILL.md" in s
        assert len(s.encode()) < 8000, name
    def markdown_targets(path):
        targets = set()
        for target in re.findall(r"\]\(([^)]+)\)", read(path)):
            if re.match(r"^(https?://|mailto:|#)", target):
                continue
            q = (path.parent / target.split("#", 1)[0]).resolve()
            if q.suffix == ".md":
                targets.add(q)
        return targets

    mapfile = SKILL / "MAP.md"
    scope = SKILL / "references" / "advanced-scope.md"
    assert markdown_targets(SKILL / "SKILL.md") == {mapfile}, "entry loads only the optional map"
    direct = markdown_targets(mapfile)
    fixed_twelve = ("learning-visual", "retail-visual", "ad-visual", "data-visual", "arch-os-visual",
                   "game-hub-visual", "pixel-game-visual", "game-3d-visual", "architecture-portfolio-visual",
                   "story-deck-visual", "a1-board-visual", "static-caption-visual")
    modules = {SKILL / "references" / f"{slug}.md" for slug in fixed_twelve}
    assert modules <= direct, "all twelve visual domains remain one click from the map"
    guarded = {SKILL / "references" / f"{slug}.md" for slug in ("product-interaction", "ui-states", "motion-sound")}
    assert not direct & guarded and scope in direct
    assert guarded <= markdown_targets(scope)
    public_reachable, pending = set(), [mapfile]
    while pending:
        q = pending.pop()
        if q in public_reachable or q == scope:
            continue
        public_reachable.add(q)
        pending.extend(markdown_targets(q))
    assert not public_reachable & guarded, "no unguarded local Markdown route into the advanced modules"
    reachable = public_reachable | {scope} | guarded
    refs = set((SKILL / "references").glob("*.md"))
    assert refs <= reachable, ("orphaned references", refs - reachable)
    print("routes: 12 direct visual modules, all references reachable, no direct Markdown route to advanced modules; files are still bundled")
    print("canonical Markdown files and resolving links:", check_links(ROOT))
    dg = digest_tree(SKILL)
    with tempfile.TemporaryDirectory(prefix="design-craft-check-") as temp:
        for target, name, native in [("codex",ENTRY[0],".agents"),("claude",ENTRY[1],".claude"),("gemini",ENTRY[2],".gemini"),("antigravity",None,".agents")]:
            dest = Path(temp) / target
            cmd = [sys.executable,str(ROOT/"scripts"/"stage.py"),target,str(dest)]
            subprocess.run(cmd,check=True,capture_output=True,text=True)
            staged = dest / native / "skills" / "design-craft"
            assert digest_tree(staged) == digest_tree(dest/"skills"/"design-craft") == dg
            if name:
                assert (dest/name).is_file()
            else:
                assert not any((dest / adapter).exists() for adapter in ENTRY), "Antigravity workspace is skill-only"
            before = digest_tree(dest)
            bad = subprocess.run(cmd,capture_output=True)
            assert bad.returncode != 0 and digest_tree(dest) == before
            print(f"{target}: matching native and canonical trees, links {check_links(dest)}, overwrite refused")
    print("PASS: file structure and local staging, not CLI runtime or agent performance")

if __name__ == "__main__":
    main()

