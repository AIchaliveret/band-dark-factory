JOB:

Goal: [paste task dari panitia saat task reveal]

Constraints:
- Must build and run from clean container with no outbound network.
- No API keys in repo. Use environment variables.

Workflow:
1. Architect: post plan + work items
2. Builder: implement one by one
3. Checker: rerun tests itself, approve / reject, no Done without Checker APPROVED
4. Architect: close when all work items Done

Rules:
- One room, one plan, one board.
- All handoffs use @mention in the room.
- Human sends one dispatch message per stage.
- No seat approves its own work.
