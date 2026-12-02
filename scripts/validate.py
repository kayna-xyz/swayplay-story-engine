#!/usr/bin/env python3
"""Validate chapter JSON files against schemas/chapter.schema.json plus cross-reference checks.
Usage: .venv/bin/python scripts/validate.py stories/<id>/chapters/ch01.json [...]"""
import json, sys, pathlib
from jsonschema import Draft202012Validator

root = pathlib.Path(__file__).resolve().parent.parent
schema = json.loads((root / "schemas/chapter.schema.json").read_text())
v = Draft202012Validator(schema)
bad = 0
for f in sys.argv[1:]:
    d = json.loads(pathlib.Path(f).read_text())
    errs = [f"schema: {'/'.join(map(str, e.absolute_path))}: {e.message}" for e in v.iter_errors(d)]
    if not errs:
        scenes = {s["scene_id"] for s in d["narrative"]}
        cines = {c["id"] for c in d["cinematic_markers"]}
        for dec in d["decisions"]:
            if dec["scene_id"] not in scenes: errs.append(f"{dec['id']}: unknown scene {dec['scene_id']}")
            for o in dec["options"]:
                if o.get("rejoin_at") not in (None, "end") and o["rejoin_at"] not in scenes: errs.append(f"{o['id']}: bad rejoin_at")
                t = o["consequence"].get("cinematic_trigger")
                if t and t not in cines: errs.append(f"{o['id']}: unknown cinematic {t}")
        for e in d["encounters"]:
            for s in e["available_in_scenes"]:
                if s not in scenes: errs.append(f"encounter {e['character_id']}: unknown scene {s}")
        for c in d["cinematic_markers"]:
            if c["scene_id"] not in scenes: errs.append(f"{c['id']}: unknown scene")
    print(("FAIL " if errs else "OK   ") + f)
    for e in errs: print("   ", e)
    bad += bool(errs)
sys.exit(1 if bad else 0)
