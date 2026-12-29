# Phantasmagorium
A Python prototype for choosing video takes within a production budget.

## Try it offline
Use Python 3.11+ with no additional packages.

    python engine.py demo.json
    python -m unittest -v

A suitcase waits at an empty station. The first take drifts. The second uses
the reviewer’s correction and passes. The next shot needs human review when
the simulated budget runs out. All filenames, scores and costs are fixtures.

## Integration
Pass select() a callback accepting a shot, zero-based take index and prompt.
Return file, score and correction. The optional review.review(path, prompt, model)
adapter sends an MP4 to OpenRouter when explicitly invoked. It needs an
OPENROUTER_API_KEY environment variable and a model supporting video and JSON.
It can incur charges and transmit content to a third party. The demo never calls it.

Costs are estimates per attempt including review. No live generation, durable
billing ledger or rendering yet. Do not rely on the simulator for real spending
control. Keep secrets and production projects outside this checkout.
