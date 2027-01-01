# Confirmation state machine

## Design

Proposals create immutable request tickets. Explicit confirmation checks request identity, cancellation and existing slot conflicts; committing a changed appointment replaces its previous slot. Timestamp input is canonicalized to local seconds, with timezone offsets rejected to avoid ambiguous semantics.

## Reproduce

Use Python 3.12. All examples use educational data; no credentials or real personal data are required.

```sh

python -m unittest -v test_workflows
python workflows.py
```

## Container demo

```sh
docker build -t portfolio-demo .
docker run --rm portfolio-demo
```

## Evidence and boundaries

19 local checks exercise stale confirmations, cancelled requests, conflict, immutable tickets, timestamp validation and rebooking. Lexical policy retrieval abstains on ties and unsupported questions.

## Next validation

Persist request IDs and audit records; model time zones, appointment durations and clinician-specific availability before any real integration.

See [CI runs](https://github.com/varunburma01/healthcare-ai-workflows/actions) for commit-specific test and container status.
