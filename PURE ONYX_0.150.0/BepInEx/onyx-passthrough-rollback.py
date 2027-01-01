#!/usr/bin/env python
"""Rollback M1: remove ONLY files listed in onyx-passthrough-manifest.json
(+ manifest/rollback themselves). Original game files untouched."""
import json, os, sys
GAME = os.environ.get("PURE_ONYX_PATH", r"C:\Users\anton\Downloads\PURE ONYX_0.150.0")
man = os.path.join(GAME, "BepInEx", "onyx-passthrough-manifest.json")
files = []
if os.path.isfile(man):
    files = list(json.load(open(man, encoding="utf-8"))["files"].keys())
removed = []
for rel in files + [r"BepInEx\onyx-passthrough-manifest.json", r"BepInEx\onyx-passthrough-rollback.py"]:
    p = os.path.join(GAME, rel)
    if os.path.isfile(p):
        os.remove(p); removed.append(rel)
for d in [r"BepInEx\plugins\OnyxPassthrough", r"BepInEx\plugins", r"BepInEx\core", "BepInEx"]:
    try: os.rmdir(os.path.join(GAME, d))
    except Exception: pass
print(json.dumps({"ok": True, "removed": removed}))
