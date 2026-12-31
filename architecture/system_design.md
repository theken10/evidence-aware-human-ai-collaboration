# System design

1. **Query/context parser:** detects missing criteria and material ambiguity.
2. **Evidence retrieval:** retrieves from a controlled, versioned corpus.
3. **Claim-evidence mapper:** links atomic claims to source passages.
4. **Evidence assessor:** evaluates relevance, credibility, freshness, and conflict.
5. **Response selector:** chooses ANSWER, VERIFY, ASK, or ABSTAIN.
6. **Human review interface:** enables source inspection and claim-level challenge.
7. **Audit/evaluation layer:** records versions, decisions, evidence IDs, and outcomes.

## Current implementation status
This repository implements a transparent heuristic evidence assessor and response selector over synthetic scenarios. It does not yet implement a language model, retrieval system, claim-entailment model, user interface, or human-feedback learning.
