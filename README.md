# Healthcare Administrative Workflow Simulator

This project explores a practical administrative problem: an appointment should not change until the user confirms the proposed action. A small policy lookup routes uncertain questions to staff. All records and actions are fictional. No real healthcare system, real PHI, medical diagnosis, voice assistant, live LLM, or external calendar integration.

## Run
Python 3.10+; standard library only. `python workflows.py` and `python -m unittest -v test_workflows`.

## Architecture
`propose` → pending request → explicit `confirm` → simulated calendar update. Revised requests invalidate stale confirmations; cancel prevents update; repeated confirmation does not duplicate a record. Separately, token overlap retrieves one local fictional policy with a source ID; ambiguous or unsupported input routes to staff. The policy retrieval is lexical, not a generative RAG implementation.

## Validation
14 historical tests cover pending/confirmation flow, duplicate confirmation, stale requests, cancellation, invalid dates and IDs, four policy categories, unsupported and ambiguous questions. See `current_tests.txt` for exact results. This is behavioral testing on authored cases, not actual patient workflow, production reliability, medical correctness or LLM accuracy.

## Next steps
Build a reviewed UI, add persistent request IDs, conflict detection and audit events, then separately integrate speech and an LLM adapter with mocked tests and opt-in live validation. Human review remains required.

## Engineering guide
See [engineering and reproduction guide](ENGINEERING.md) for CI, container usage, and release gates.

## Development note
This simulator was developed with AI assistance. The recorded tests cover the demonstration, not a production workflow or independent candidate implementation.

### January 2027 workflow update
19 local tests passed after introducing immutable tickets, canonical local timestamps, slot conflict checks and rebooking. This remains a single resource simulator.

Personal reproduction and extension tasks: [contribution record](https://github.com/varunburma01/portfolio-project-roadmap/blob/main/CONTRIBUTIONS.md#healthcare-workflows).
