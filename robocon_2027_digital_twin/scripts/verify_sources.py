#!/usr/bin/env python3
"""Verify SHA-256 checksums of immutable reference assets listed in docs/checkpoint_0/source_manifest.yaml."""

import hashlib
from pathlib import Path
import sys
import yaml


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def main() -> int:
    ws_root = Path(__file__).resolve().parents[1]
    manifest_path = ws_root / "docs" / "checkpoint_0" / "source_manifest.yaml"
    parent_root = ws_root.parent  # C:\3D Projects\AutoRobo

    manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
    verified = 0
    changed = 0
    missing = 0

    for src in manifest.get("sources", []):
        paths = src.get("paths") or ([src["path"]] if "path" in src else [])
        hashes = src.get("sha256")
        if isinstance(hashes, str):
            hashes = [hashes]
        for rel_path, expected_hash in zip(paths, hashes):
            full_path = parent_root / rel_path
            if not full_path.exists():
                print(f"[MISSING]  {rel_path}")
                missing += 1
                continue
            actual = sha256_file(full_path)
            if actual == expected_hash.upper():
                print(f"[VERIFIED] {rel_path}")
                verified += 1
            else:
                print(f"[CHANGED]  {rel_path} (expected {expected_hash}, got {actual})")
                changed += 1

    print(f"Summary: verified={verified}, changed={changed}, missing={missing}")
    return 1 if (changed > 0 or missing > 0) else 0


if __name__ == "__main__":
    sys.exit(main())
