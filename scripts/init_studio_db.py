#!/usr/bin/env python3
"""Initialize the local GLOBAL AI WORLD production ledger."""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "studio" / "global_ai_world.db"
DB.parent.mkdir(parents=True, exist_ok=True)

SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS projects (
  id INTEGER PRIMARY KEY,
  slug TEXT NOT NULL UNIQUE,
  title TEXT NOT NULL,
  language TEXT NOT NULL DEFAULT 'ne',
  aspect_ratio TEXT NOT NULL DEFAULT '9:16',
  status TEXT NOT NULL DEFAULT 'draft',
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS scenes (
  id INTEGER PRIMARY KEY,
  project_id INTEGER NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
  scene_no INTEGER NOT NULL,
  title TEXT NOT NULL,
  prompt TEXT NOT NULL DEFAULT '',
  narration TEXT NOT NULL DEFAULT '',
  status TEXT NOT NULL DEFAULT 'planned',
  UNIQUE(project_id, scene_no)
);
CREATE TABLE IF NOT EXISTS assets (
  id INTEGER PRIMARY KEY,
  scene_id INTEGER REFERENCES scenes(id) ON DELETE SET NULL,
  asset_type TEXT NOT NULL,
  file_path TEXT NOT NULL,
  sha256 TEXT,
  model_name TEXT,
  license TEXT,
  source_url TEXT,
  attribution TEXT,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS renders (
  id INTEGER PRIMARY KEY,
  project_id INTEGER NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
  file_path TEXT NOT NULL,
  width INTEGER,
  height INTEGER,
  duration_seconds REAL,
  video_codec TEXT,
  audio_codec TEXT,
  validation_status TEXT NOT NULL DEFAULT 'pending',
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS model_registry (
  id INTEGER PRIMARY KEY,
  model_name TEXT NOT NULL,
  model_version TEXT,
  model_type TEXT NOT NULL,
  license TEXT,
  source_url TEXT,
  local_path TEXT,
  notes TEXT
);
"""
with sqlite3.connect(DB) as conn:
    conn.executescript(SCHEMA)
    conn.execute(
        "INSERT OR IGNORE INTO projects(slug,title) VALUES(?,?)",
        ("episode-06", "GLOBAL AI WORLD — Episode 06"),
    )
print(f"Studio database ready: {DB}")
