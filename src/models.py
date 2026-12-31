from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional

class Action(str, Enum):
    ANSWER = "ANSWER"
    VERIFY = "VERIFY"
    ASK = "ASK"
    ABSTAIN = "ABSTAIN"

@dataclass(frozen=True)
class EvidenceItem:
    source_id: str
    text: str
    relevance: float
    credibility: float
    freshness: float = 1.0
    supports_claim: Optional[bool] = None

    def __post_init__(self):
        for name in ("relevance", "credibility", "freshness"):
            if not 0.0 <= getattr(self, name) <= 1.0:
                raise ValueError(f"{name} must be between 0 and 1")

@dataclass
class QueryContext:
    query: str
    ambiguous: bool = False
    ambiguity_reason: Optional[str] = None
    evidence: List[EvidenceItem] = field(default_factory=list)
    high_stakes: bool = False

@dataclass(frozen=True)
class EvidenceAssessment:
    evidence_count: int
    mean_relevance: float
    mean_credibility: float
    mean_freshness: float
    support_ratio: Optional[float]
    conflict_detected: bool
    unsupported: bool
    reasons: List[str]

@dataclass(frozen=True)
class PolicyDecision:
    action: Action
    reasons: List[str]
    assessment: EvidenceAssessment
