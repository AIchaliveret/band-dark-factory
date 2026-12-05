# FACTORY.md

## Factory Name: [ISI NAMA FACTORY KAMU]

## Model Strategy - Small Model Category
- Model: [Nama + versi model kecil, contoh: Qwen kecil / Gemma kecil / Llama kecil]
- Access: API / Local
- Provider: [Nama provider API]
- Why small model: Low cost, low compute, stable for small work items. Quality comes from clear mandates, small tasks, and strict review, not from model size.

## Seats
1. Architect - planning + breakdown
2. Builder - implementation
3. Reviewer + Tester - quality gate

## Collaboration Rules
- One room, one plan, one board.
- All handoffs use @mention in the room.
- No seat approves its own work.
- Human is only for decisions, not for relaying messages.

## Quality Gate
- No work item is Done without Reviewer APPROVED.
- Service must start from clean container with no outbound network.
- No API keys in repo. Use environment variables.

## Reused Tools
- List here what you reused: open-source libraries, models, your own earlier tools.
