# room.py - Stage 1: one room, one dispatch, one work item
# Standard library only. No API, no key, no credential.
import json
import sys
from pathlib import Path

ROOM_FILE = Path("room.json")

def build_room(bad=False):
    if bad:
        # Bad result for Checker to catch
        return {
            "room": "room-1",
            "dispatch": 1,
            "stage": 1,
            "work_item": "create-room-state",
            "status": "Done",
            # Missing acceptance field on purpose
        }
    return {
        "room": "room-1",
        "dispatch": 1,
        "stage": 1,
        "work_item": "create-room-state",
        "status": "Done",
        "acceptance": "room.json exists, has room/dispatch/stage, no credential",
        "credentials": [],
    }

if __name__ == "__main__":
    bad = "--bad" in sys.argv
    data = build_room(bad=bad)
    ROOM_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Wrote {ROOM_FILE} bad={bad} status={data['status']}")
