# Evidence-Aware Human–AI Collaboration

**Research question:** When should an AI system answer, verify, ask, or abstain?

This repository contains an early Python prototype and reproducible evaluation scaffold for studying evidence-aware response selection in generative AI.

## Core idea
Rather than treating every prompt as a request that must receive a confident answer, the system examines query ambiguity and evidence quality, then selects one of four actions:

- **ANSWER** when available evidence passes the prototype's checks.
- **VERIFY** when evidence is incomplete, stale, weak, or conflicting.
- **ASK** when the request is materially ambiguous.
- **ABSTAIN** when evidence is absent/unsupported or the request is outside the prototype's safe scope.

## Current implementation
- Transparent heuristic evidence assessment.
- Four-action response policy.
- Synthetic scenarios for supported, ambiguous, conflicting, unsupported, stale, and high-risk cases.
- Unit tests and a small policy smoke-test.

## Quick start
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
python -m src.run_demo
python -m experiments.evaluate
```

## Project structure
- `src/`: evidence assessment and action selection.
- `datasets/`: synthetic scenarios and schema.
- `experiments/`: reproducible policy check.
- `tests/`: unit tests.
- `research/`: problem, gap, research questions and methods.
- `architecture/`: system design.
- `ethics/`: privacy and participant safeguards.
- `references/`: starter bibliography.

## Research integrity
This is an initial prototype scaffold, not a validated research result. Synthetic scenarios are authored for code-path testing and are not a representative benchmark. No human-participant study, real-world deployment, calibrated confidence score, or empirical finding is claimed. Heuristic thresholds are provisional and must be validated.

## Planned next steps
1. Complete a documented literature review and refine the research gap with a supervisor.
2. Build a manually reviewed evidence benchmark with clear annotation criteria.
3. Add claim-to-source entailment and source-quality assessment.
4. Compare answer-only, explanation-first, and evidence-aware baselines.
5. Evaluate technical reliability before any human study.
6. Obtain ethics approval before recruiting participants.
7. Report limitations and negative as well as positive findings.

## Scope
Initial focus is low-risk academic and knowledge-work tasks. This prototype does not provide medical, legal, hiring, credit, or other high-stakes advice.

## License
MIT. See `LICENSE`.
