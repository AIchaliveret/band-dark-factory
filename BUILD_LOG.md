\# BUILD\_LOG - Stage 3



Work item: create-build-state

Files: build.py, build\_checker.py, build.json

Depends on: dispatch-001 - dispatch.json status Done, room.json status Done



Run 1 - Bad result, Checker REJECT

python build.py --bad

python build\_checker.py

Result: REJECT: missing artifact; missing acceptance; credentials not empty; forbidden word: api\_key



Fix by Builder

Added artifact and acceptance field, set credentials to \[] in build.py good path.



Run 2 - Good result, Checker APPROVED

python build.py

python build\_checker.py

Result: APPROVED: build.json has build\_id, job\_id, artifact, acceptance, no credential



How to test from clean state

del build.json

python room.py

python dispatch.py

python build.py

python build\_checker.py

Must end with APPROVED. No API, no key, no credential.

