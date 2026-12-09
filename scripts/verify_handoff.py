"""Validate a local handoff ledger, not the truth or quality of its evidence."""
import argparse
import json
from pathlib import Path

REQUIRED = {
    "static-visual-inspected": "viewed-export",
    "physical-print-inspected": "observed-physical-print",
    "audio-verified": "listened-audio",
    "runtime-tested": "ran-runtime",
    "native-editability-verified": "opened-native-file",
}

def verify(doc, root):
    if not isinstance(doc, dict) or not isinstance(doc.get("outputs"), list) or not doc["outputs"]:
        return ["outputs: expected nonempty list"]
    errors = []
    seen = set()
    for index, row in enumerate(doc["outputs"], 1):
        if not isinstance(row, dict):
            errors.append(f"output {index}: expected object")
            continue
        name, status, claims = (row.get(k) for k in ("path", "status", "claims"))
        if not isinstance(name, str) or not name.strip() or Path(name).is_absolute() or ".." in Path(name).parts:
            errors.append(f"output {index}: invalid relative path")
            continue
        path = (root / name).resolve()
        if not path.is_relative_to(root):
            errors.append(f"{name}: path escapes artifact root")
            continue
        if path in seen:
            errors.append(f"{name}: duplicate output")
        seen.add(path)
        if status not in ("ready", "pending") or not isinstance(claims, list):
            errors.append(f"{name}: invalid status or claims")
            continue
        if status == "ready" and not path.is_file():
            errors.append(f"{name}: ready file is missing")
        if status == "pending" and (claims or not isinstance(row.get("reason"), str) or not row["reason"].strip()):
            errors.append(f"{name}: pending requires reason and no claims")
        for claim in claims:
            kind = claim.get("kind") if isinstance(claim, dict) else None
            need = REQUIRED.get(kind) if isinstance(kind, str) else None
            if not need:
                errors.append(f"{name}: unknown claim")
                continue
            ev = claim.get("evidence")
            if not isinstance(ev, dict) or ev.get("kind") != need or not isinstance(ev.get("note"), str) or not ev["note"].strip():
                errors.append(f"{name}: {kind} requires {need} and an observation note")
    return errors

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest", type=Path)
    ap.add_argument("artifact_root", type=Path)
    args = ap.parse_args()
    try:
        root = args.artifact_root.resolve(strict=True)
        if not root.is_dir():
            return ap.exit(2, "Artifact root must be a directory\n")
        errors = verify(json.loads(args.manifest.read_text(encoding="utf-8")), root)
    except (OSError, ValueError, RuntimeError) as exc:
        return ap.exit(2, f"Cannot load handoff: {exc}\n")
    for error in errors:
        print("BLOCK", error)
    if not errors:
        print("PASS: ledger and output paths only; observations, scope and readiness are not authenticated.")
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
