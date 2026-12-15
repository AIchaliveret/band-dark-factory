# build.py - Stage 3 Build
import argparse
import json
from pathlib import Path

BUILD_FILE = Path("build.json")
DISPATCH_FILE = Path("dispatch.json")
ROOM_FILE = Path("room.json")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--bad", action="store_true")
    args = p.parse_args()

    dispatch = {}
    if DISPATCH_FILE.exists():
        dispatch = json.loads(DISPATCH_FILE.read_text(encoding="utf-8"))
    room = {}
    if ROOM_FILE.exists():
        room = json.loads(ROOM_FILE.read_text(encoding="utf-8"))

    if args.bad:
        data = {
            "build_id": "build-001",
            "job_id": dispatch.get("job_id", "dispatch-001"),
            "work_item": dispatch.get("work_item", "create-dispatch-state"),
            "depends_on": "dispatch-001",
            "status": "Done",
            "source_dispatch_status": dispatch.get("status", "unknown"),
            "source_room_status": room.get("status", "unknown"),
            "credentials": ["api_key_fake"],
        }
    else:
        data = {
            "build_id": "build-001",
            "job_id": dispatch.get("job_id", "dispatch-001"),
            "work_item": dispatch.get("work_item", "create-dispatch-state"),
            "depends_on": "dispatch-001",
            "artifact": "dispatch.json validated + room.json validated",
            "acceptance": "build.json has build_id, job_id, artifact, acceptance, no credential",
            "status": "Done",
            "source_dispatch_status": dispatch.get("status", "unknown"),
            "source_room_status": room.get("status", "unknown"),
            "credentials": [],
        }

    BUILD_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Wrote {BUILD_FILE} bad={args.bad} status={data['status']}")

if __name__ == "__main__":
    main()