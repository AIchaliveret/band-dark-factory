# build_checker.py - Checker for Stage 3
import json
import sys
from pathlib import Path

data = json.loads(Path("build.json").read_text(encoding="utf-8"))
text = Path("build.json").read_text(encoding="utf-8").lower()
dispatch = json.loads(Path("dispatch.json").read_text(encoding="utf-8"))

errors = []
for field in ["build_id", "job_id", "artifact", "acceptance"]:
    if field not in data:
        errors.append(f"missing {field}")
if data.get("depends_on") != "dispatch-001":
    errors.append("wrong depends_on")
if data.get("job_id") != dispatch.get("job_id"):
    errors.append("job_id mismatch with dispatch.json")
if data.get("credentials") != []:
    errors.append("credentials not empty")
for word in ["api_key", "apikey", "password", "token", "secret"]:
    if word in text:
        errors.append(f"forbidden word: {word}")

if errors:
    print("REJECT:", "; ".join(errors))
    sys.exit(1)

print("APPROVED: build.json has build_id, job_id, artifact, acceptance, no credential")