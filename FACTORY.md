# FACTORY.md

## Factory Name: GENIOS Guardian - BAND Dark Factory

## Model Strategy - Small Model Category
- Model: Llama 3.1 8B
- Maker: Meta
- Parameters: 8B - Small open-weight model
- Access: API
- Provider: Groq
- Why small model: Low cost, low compute, low latency, stable for small work items. Quality comes from clear mandates, small tasks, and strict review, not from model size. One Meta model is reused for all 3 seats to keep cost and energy low.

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
- BAND Desktop
- Meta Llama 3.1 8B via Groq API
- Open-source libraries as needed for the task, listed in the project README at submission time.
