"""Validate a local handoff ledger, not the truth or quality of its evidence."""
import argparse
import json
from pathlib import Path, PurePosixPath

REQUIRED = {
    "static-visual-inspected": "viewed-export",
    "physical-print-inspected": "observed-physical-print",
    "audio-verified": "listened-audio",
    "runtime-tested": "ran-runtime",
    "native-editability-verified": "opened-native-file",
}

def output_path(root, value):
    if (not isinstance(value, str) or not value or value.strip() != value
            or any(c in value for c in (chr(92), ":", chr(0)))):
        raise ValueError("expected portable relative path")
    p = PurePosixPath(value)
    if p.is_absolute() or not p.parts or any(part in ("", ".", "..") for part in value.split("/")):
        raise ValueError("expected portable relative path")
    result = (root / p).resolve()
    if not result.is_relative_to(root):
        raise ValueError("path escapes artifact root")
    return result


def verify(doc, root, expected=None, require_ready=False):
    if not isinstance(doc, dict) or not isinstance(doc.get("outputs"), list) or not doc["outputs"]:
        return ["outputs: expected nonempty list"]
    errors = []
    seen, ready, declared = set(), set(), set()
    required_paths = set()
    if require_ready and expected is None:
        errors.append("require-ready needs an independent expected output list")
    if expected is not None:
        if not isinstance(expected, list) or not expected:
            errors.append("expected: provide a nonempty JSON list of file paths")
        else:
            for value in expected:
                try:
                    p = output_path(root, value)
                except ValueError as exc:
                    errors.append(f"expected path: {exc}")
                    continue
                if p in required_paths:
                    errors.append(f"expected path repeated: {value}")
                required_paths.add(p)
    for index, row in enumerate(doc["outputs"], 1):
        if not isinstance(row, dict):
            errors.append(f"output {index}: expected object")
            continue
        name, status, claims = (row.get(k) for k in ("path", "status", "claims"))
        try:
            path = output_path(root, name)
        except ValueError as exc:
            errors.append(f"output {index}: {exc}")
            continue
        if path in seen:
            errors.append(f"{name}: duplicate output")
        seen.add(path)
        if status not in ("ready", "pending") or not isinstance(claims, list):
            errors.append(f"{name}: invalid status or claims")
            continue
        declared.add(path)
        if status == "ready":
            if path.is_file():
                ready.add(path)
            else:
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
    for missed in sorted(required_paths - declared):
        errors.append(f"{missed.relative_to(root)}: missing from handoff ledger")
    if require_ready:
        for pending in sorted((required_paths & declared) - ready):
            errors.append(f"{pending.relative_to(root)}: required output is not ready")
    return errors

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest", type=Path)
    ap.add_argument("artifact_root", type=Path)
    ap.add_argument("--expected", type=Path, help="Independent original list of required paths, JSON array")
    ap.add_argument("--require-ready", action="store_true", help="Reject pending items from the expected list")
    args = ap.parse_args()
    if args.require_ready and not args.expected:
        ap.error("--require-ready requires --expected")
    try:
        root = args.artifact_root.resolve(strict=True)
        if not root.is_dir():
            return ap.exit(2, "Artifact root must be a directory\n")
        expected = json.loads(args.expected.read_text(encoding="utf-8")) if args.expected else None
        if args.expected and expected is None:
            raise ValueError("expected output list cannot be null")
        errors = verify(json.loads(args.manifest.read_text(encoding="utf-8")), root, expected, args.require_ready)
    except (OSError, ValueError, RuntimeError) as exc:
        return ap.exit(2, f"Cannot load handoff: {exc}\n")
    for error in errors:
        print("BLOCK", error)
    if not errors:
        print("PASS: ledger and output paths only; observations, scope and readiness are not authenticated.")
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
