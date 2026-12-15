# run_all.py - Stage 4 Final Run
import subprocess
import sys
from pathlib import Path

def run(cmd):
    print(f"> {' '.join(cmd)}")
    result = subprocess.run(cmd, text=True, capture_output=True)
    print(result.stdout.strip())
    if result.stderr:
        print(result.stderr.strip())
    return result

def main():
    steps = [
        ["python", "room.py"],
        ["python", "checker.py"],
        ["python", "dispatch.py"],
        ["python", "dispatch_checker.py"],
        ["python", "build.py"],
        ["python", "build_checker.py"],
    ]
    for cmd in steps:
        r = run(cmd)
        if r.returncode != 0:
            print("FINAL RESULT: REJECT - pipeline stopped at", " ".join(cmd))
            sys.exit(1)

    report = """# FINAL_REPORT - BAND Dark Factory Pipeline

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
"""
    Path("FINAL_REPORT.md").write_text(report, encoding="utf-8")
    print("Wrote FINAL_REPORT.md")
    print("FINAL RESULT: APPROVED - all stages passed")

if __name__ == "__main__":
    main()