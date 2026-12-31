from statistics import mean
from .models import EvidenceAssessment, EvidenceItem

def assess_evidence(items: list[EvidenceItem]) -> EvidenceAssessment:
    if not items:
        return EvidenceAssessment(0, 0.0, 0.0, 0.0, None, False, True,
                                 ["No evidence items were supplied."])
    relevance = mean(x.relevance for x in items)
    credibility = mean(x.credibility for x in items)
    freshness = mean(x.freshness for x in items)
    labels = [x.supports_claim for x in items if x.supports_claim is not None]
    ratio = sum(labels) / len(labels) if labels else None
    conflict = bool(labels) and any(labels) and not all(labels)
    reasons = []
    if relevance < .60: reasons.append("Evidence relevance is below the demonstration threshold.")
    if credibility < .60: reasons.append("Average source credibility is below the demonstration threshold.")
    if freshness < .50: reasons.append("Evidence may be outdated.")
    if conflict: reasons.append("Evidence items disagree about claim support.")
    if ratio is None: reasons.append("Claim-level support labels are unavailable.")
    if ratio is not None and ratio < .50: reasons.append("Most labelled evidence does not support the claim.")
    unsupported = relevance < .40 or credibility < .40 or (ratio is not None and ratio == 0.0)
    return EvidenceAssessment(len(items), round(relevance,3), round(credibility,3),
        round(freshness,3), None if ratio is None else round(ratio,3),
        conflict, unsupported, reasons)
