# Healthcare Administrative Workflow Simulator

AI-assisted educational prototype using fictional records only. Demonstrates confirmation-gated simulated appointment changes and grounded policy lookup. No real healthcare system, real PHI, medical diagnosis, voice assistant, live LLM, or external calendar integration.

## Run
Python 3.10+; standard library only. `python workflows.py` and `python -m unittest -v test_workflows`.

## Architecture
`propose` → pending request → explicit `confirm` → simulated calendar update. Revised requests invalidate stale confirmations; cancel prevents update; repeated confirmation does not duplicate a record. Separately, token overlap retrieves one local fictional policy with a source ID; ambiguous or unsupported input routes to staff. The policy retrieval is lexical, not a generative RAG implementation.

## Validation
14 executed tests cover pending/confirmation flow, duplicate confirmation, stale requests, cancellation, invalid dates and IDs, four policy categories, unsupported and ambiguous questions. See `current_tests.txt` for exact results. This is behavioral testing on authored cases, not actual patient workflow, production reliability, medical correctness or LLM accuracy.

## Next steps
Build a reviewed UI, add persistent request IDs, conflict detection and audit events, then separately integrate speech and an LLM adapter with mocked tests and opt-in live validation. Human review remains required.

## Engineering guide
See [engineering and reproduction guide](ENGINEERING.md) for CI, container usage, and release gates.
