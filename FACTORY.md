# FACTORY.md



## Factory Name: Band Dark Factory



## Model Strategy - Small Model Category

- Model: BAND remote agent default

- Access: BAND Desktop remote agent via band-sdk (Python)

- Provider: BAND

- Why small model: Low cost, low compute, stable for small work items. Quality comes from clear mandates, small tasks, and strict review, not from model size.



## Seats

1. Architect (@jugalachaliveret/architect) - planning + breakdown

2. Builder (@jugalachaliveret/builder) - implementation

3. Checker (@jugalachaliveret/checker) - quality gate, reviewer + tester



## Collaboration Rules

- One room, one plan, one board.

- All handoffs use @mention in the room.

- No seat approves its own work.

- Human is only for decisions, not for relaying messages.

- Human sends one dispatch message per stage.



## Quality Gate

- No work item is Done without Checker APPROVED.

- Checker reruns tests itself, does not trust Builder summary.

- Service must start from clean container with no outbound network.

- No API keys in repo. Use environment variables.



## Reused Tools

- Kickoff kit from band-ai/starfield-buildathon-2026, including scaffold and harness.

- Python standard library.

- No reused private code.

