# checker.py - Checker for Stage 1
import json
import sys
from pathlib import Path

data = json.loads(Path("room.json").read_text(encoding="utf-8"))
text = Path("room.json").read_text(encoding="utf-8").lower()

errors = []
if "acceptance" not in data:
    errors.append("missing acceptance")
if data.get("credentials") != []:
    errors.append("credentials not empty")
for word in ["api_key", "apikey", "password", "token", "secret"]:
    if word in text:
        errors.append(f"forbidden word: {word}")

if errors:
    print("REJECT:", "; ".join(errors))
    sys.exit(1)

print("APPROVED: room.json has acceptance, no credential")