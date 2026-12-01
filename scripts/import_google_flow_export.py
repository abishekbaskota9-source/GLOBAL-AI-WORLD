#!/usr/bin/env python3
"""Import a Google Flow / Google Takeout export into the local studio library.

Usage:
  python scripts/import_google_flow_export.py "C:/Users/you/Downloads/takeout.zip"
  python scripts/import_google_flow_export.py "C:/path/to/extracted/Takeout"
"""
import argparse
import hashlib
import json
import shutil
import sqlite3
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "studio" / "global_ai_world.db"
DEST = ROOT / "studio" / "imports" / "google-flow"
MEDIA_EXTS = {".mp4", ".mov", ".avi", ".wmv", ".jpg", ".jpeg", ".png", ".webp", ".wav", ".mp3"}

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def read_metadata(media):
    candidates = [
        media.with_name(media.stem + "_metadata.json"),
        media.with_suffix(".json"),
    ]
    for candidate in candidates:
        if candidate.exists():
            try:
                data = json.loads(candidate.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    return data
            except (OSError, json.JSONDecodeError):
                pass
    return {}

def pick(data, *keys):
    for key in keys:
        value = data.get(key)
        if isinstance(value, (str, int, float)) and str(value).strip():
            return str(value)
    return None

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", help="Google Takeout ZIP or extracted folder")
    args = parser.parse_args()
    source = Path(args.export).expanduser().resolve()
    if not source.exists():
        raise SystemExit(f"Export not found: {source}")
    if not DB.exists():
        raise SystemExit("Studio database missing. Run: python scripts/init_studio_db.py")

    temp = ROOT / "studio" / "imports" / "_flow_extract"
    if source.is_file() and zipfile.is_zipfile(source):
        if temp.exists():
            shutil.rmtree(temp)
        temp.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(source) as archive:
            archive.extractall(temp)
        scan_root = temp
    elif source.is_dir():
        scan_root = source
    else:
        raise SystemExit("Provide a valid Google Takeout .zip or extracted folder.")

    files = [p for p in scan_root.rglob("*") if p.is_file() and p.suffix.lower() in MEDIA_EXTS]
    if not files:
        raise SystemExit("No supported Flow media found (.mp4/.jpg/.png/.wav etc.).")

    DEST.mkdir(parents=True, exist_ok=True)
    added = 0
    with sqlite3.connect(DB) as conn:
        project = conn.execute("SELECT id FROM projects WHERE slug='episode-06'").fetchone()
        project_id = project[0] if project else None
        for item in files:
            digest = sha256(item)
            existing = conn.execute("SELECT id FROM assets WHERE sha256=?", (digest,)).fetchone()
            if existing:
                continue
            target = DEST / f"{digest[:12]}_{item.name}"
            if not target.exists():
                shutil.copy2(item, target)
            meta = read_metadata(item)
            model = pick(meta, "model", "model_name", "modelName", "model_id")
            prompt = pick(meta, "prompt", "prompt_text", "generation_prompt")
            asset_type = item.suffix.lower().lstrip(".")
            conn.execute(
                """INSERT INTO assets(scene_id, asset_type, file_path, sha256,
                   model_name, license, source_url, attribution)
                   VALUES(NULL, ?, ?, ?, ?, ?, NULL, ?)""",
                (asset_type, str(target.relative_to(ROOT)), digest, model,
                 "Google Flow export; verify applicable Google terms before reuse",
                 prompt[:1000] if prompt else "Imported from user's Google Flow export"),
            )
            added += 1
    if temp.exists():
        shutil.rmtree(temp, ignore_errors=True)
    print(f"Google Flow import complete: {added} new asset(s) added.")
    print(f"Local media library: {DEST}")
    print(f"Database: {DB}")
    print("Media stays local; do not commit large media files to GitHub.")

if __name__ == "__main__":
    main()
