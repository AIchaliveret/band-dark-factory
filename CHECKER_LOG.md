\# CHECKER\_LOG - Stage 1



Work item: create-room-state

Files: room.py, checker.py, room.json



Run 1 - Bad result, Checker REJECT

python room.py --bad

python checker.py

Result: REJECT: missing acceptance; credentials not empty



Fix by Builder

Added acceptance field, set credentials to \[] in room.py good path.



Run 2 - Good result, Checker APPROVED

python room.py

python checker.py

Result: APPROVED: room.json has acceptance, no credential



How to test from clean state

del room.json

python room.py

python checker.py

Must end with APPROVED. No API, no key, no credential.

