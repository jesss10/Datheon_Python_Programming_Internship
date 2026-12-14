#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
import shutil
import sys
from collections import Counter
from pathlib import Path


EXTENSION_CATEGORIES = {
    ".pdf": "Documents", ".doc": "Documents", ".docx": "Documents",
    ".odt": "Documents", ".rtf": "Documents", ".txt": "Documents",
    ".md": "Documents", ".csv": "Documents", ".xls": "Documents",
    ".xlsx": "Documents", ".ppt": "Documents", ".pptx": "Documents",
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images",
    ".gif": "Images", ".bmp": "Images", ".tif": "Images",
    ".tiff": "Images", ".webp": "Images", ".svg": "Images",
    ".heic": "Images", ".mp4": "Videos", ".mov": "Videos",
    ".avi": "Videos", ".mkv": "Videos", ".wmv": "Videos",
    ".webm": "Videos", ".mp3": "Audio", ".wav": "Audio",
    ".flac": "Audio", ".aac": "Audio", ".m4a": "Audio",
    ".ogg": "Audio", ".zip": "Archives", ".rar": "Archives",
    ".7z": "Archives", ".tar": "Archives", ".gz": "Archives",
    ".bz2": "Archives", ".py": "Code", ".js": "Code",
    ".ts": "Code", ".html": "Code", ".css": "Code",
    ".java": "Code", ".c": "Code", ".cpp": "Code",
    ".h": "Code", ".cs": "Code", ".go": "Code",
    ".rs": "Code", ".json": "Code", ".xml": "Code",
}


def collision_free_path(destination: Path) -> Path:
    """Return destination, or a numbered sibling if its name is occupied."""
    if not destination.exists():
        return destination
    number = 1
    while True:
        candidate = destination.with_name(
            f"{destination.stem} ({number}){destination.suffix}"
        )
        if not candidate.exists():
            return candidate
        number += 1

def organize(folder: Path, apply_changes: bool) -> tuple[int, int, int]:
    moved = 0
    planned = 0
    errors = 0
    counts: Counter[str] = Counter()

    try:
        entries = list(os.scandir(folder))
    except (PermissionError, OSError) as exc:
        print(f"ERROR: cannot read {folder}: {exc}")
        return 0, 0, 1

    for entry in entries:
        try:
            if not entry.is_file(follow_symlinks=False):
                continue
            source = Path(entry.path)
            category = EXTENSION_CATEGORIES.get(source.suffix.lower(), "Others")
            target_dir = folder / category
            destination = collision_free_path(target_dir / source.name)

            if not apply_changes:
                print(f"[DRY RUN] {source.name} -> {category}/{destination.name}")
                planned += 1
                counts[category] += 1
                continue

            target_dir.mkdir(exist_ok=True)
            # Recheck after mkdir and immediately before moving, so existing files
            # are never intentionally overwritten if a name appeared meanwhile.
            destination = collision_free_path(target_dir / source.name)
            shutil.move(str(source), str(destination))
            print(f"MOVED     {source.name} -> {category}/{destination.name}")
            moved += 1
            counts[category] += 1
        except (PermissionError, FileExistsError, OSError, shutil.Error) as exc:
            print(f"ERROR: {entry.name}: {exc}")
            errors += 1

    total = planned if not apply_changes else moved
    print("\nSummary")
    print(f"  Mode: {'apply' if apply_changes else 'dry run'}")
    print(f"  Files {'moved' if apply_changes else 'planned'}: {total}")
    print(f"  Errors: {errors}")
    if counts:
        print("  By category: " + ", ".join(
            f"{name}={count}" for name, count in sorted(counts.items())
        ))
    return moved, planned, errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sort files in a directory into folders by file type."
    )
    parser.add_argument("folder", type=Path, help="directory whose files to organize")
    parser.add_argument(
        "--apply", action="store_true",
        help="actually move files (without this flag, only preview changes)",
    )
    args = parser.parse_args()

    folder = args.folder.expanduser().resolve()
    if not folder.exists() or not folder.is_dir():
        print(f"ERROR: not a directory: {folder}", file=sys.stderr)
        return 2
    _, _, errors = organize(folder, args.apply)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
