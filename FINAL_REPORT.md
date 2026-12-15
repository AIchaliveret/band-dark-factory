# FINAL_REPORT - BAND Dark Factory Pipeline

Pipeline: room -> dispatch -> build, each with Checker REJECT and APPROVED proof.

Stage 1 - room
- python room.py -> room.json
- python checker.py -> APPROVED: room.json has acceptance, no credential

Stage 2 - dispatch
- python dispatch.py -> dispatch.json, reads room.json
- python dispatch_checker.py -> APPROVED: dispatch.json has job_id, work_item, roles, acceptance, no credential

Stage 3 - build
- python build.py -> build.json, reads dispatch.json + room.json
- python build_checker.py -> APPROVED: build.json has build_id, job_id, artifact, acceptance, no credential

Final Run
- python run_all.py
- Result: FINAL APPROVED - all 3 checkers passed, no API, no key, no credential.

How to test from clean state
del room.json dispatch.json build.json
python run_all.py
Must end with FINAL APPROVED.
