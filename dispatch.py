# dispatch.py - Stage 2 Dispatch
import argparse
import json
from pathlib import Path

DISPATCH_FILE = Path("dispatch.json")
ROOM_FILE = Path("room.json")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--bad", action="store_true")
    args = p.parse_args()

    room = {}
    if ROOM_FILE.exists():
        room = json.loads(ROOM_FILE.read_text(encoding="utf-8"))

    if args.bad:
        data = {
            "job_id": "dispatch-001",
            "work_item": "create-dispatch-state",
            "depends_on": "create-room-state",
            "roles": {"architect": "define", "builder": "build", "checker": "check"},
            "status": "Done",
            "source_room_status": room.get("status", "unknown"),
            "credentials": ["api_key_fake"],
        }
    else:
        data = {
            "job_id": "dispatch-001",
            "work_item": "create-dispatch-state",
            "depends_on": "create-room-state",
            "roles": {"architect": "define dispatch fields", "builder": "write dispatch.py", "checker": "validate dispatch.json"},
            "acceptance": "dispatch.json has job_id, work_item, roles, acceptance, no credential",
            "status": "Done",
            "source_room_status": room.get("status", "unknown"),
            "credentials": [],
        }

    DISPATCH_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Wrote {DISPATCH_FILE} bad={args.bad} status={data['status']}")

if __name__ == "__main__":
    main()