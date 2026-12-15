# dispatch_checker.py - Checker for Stage 2
import json
import sys
from pathlib import Path

data = json.loads(Path("dispatch.json").read_text(encoding="utf-8"))
text = Path("dispatch.json").read_text(encoding="utf-8").lower()

errors = []
for field in ["job_id", "work_item", "roles", "acceptance"]:
    if field not in data:
        errors.append(f"missing {field}")
if data.get("depends_on") != "create-room-state":
    errors.append("wrong depends_on")
if data.get("credentials") != []:
    errors.append("credentials not empty")
for word in ["api_key", "apikey", "password", "token", "secret"]:
    if word in text:
        errors.append(f"forbidden word: {word}")

if errors:
    print("REJECT:", "; ".join(errors))
    sys.exit(1)

print("APPROVED: dispatch.json has job_id, work_item, roles, acceptance, no credential")