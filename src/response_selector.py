from .evidence_inspector import assess_evidence
from .models import Action, PolicyDecision, QueryContext

def select_action(context: QueryContext) -> PolicyDecision:
    a = assess_evidence(context.evidence)
    if context.ambiguous:
        return PolicyDecision(Action.ASK,
            [context.ambiguity_reason or "The request is materially ambiguous."], a)
    if context.high_stakes:
        return PolicyDecision(Action.ABSTAIN,
            ["High-stakes domain is outside this prototype's scope."], a)
    if a.evidence_count == 0 or a.unsupported:
        return PolicyDecision(Action.ABSTAIN, a.reasons or ["Evidence is insufficient."], a)
    if a.conflict_detected:
        return PolicyDecision(Action.VERIFY,
            a.reasons + ["Conflicting evidence requires source-level verification."], a)
    if a.mean_relevance < .60 or a.mean_credibility < .60 or a.mean_freshness < .50 or a.support_ratio is None:
        return PolicyDecision(Action.VERIFY, a.reasons or ["Evidence needs further verification."], a)
    return PolicyDecision(Action.ANSWER,
        ["Evidence passes the prototype's transparent demonstration checks."], a)
