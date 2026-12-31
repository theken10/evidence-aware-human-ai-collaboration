import pytest
from src.models import Action, EvidenceItem, QueryContext
from src.response_selector import select_action

def ev(support=True, relevance=.9, credibility=.9, freshness=.9, sid="S"):
    return EvidenceItem(sid, "synthetic passage", relevance, credibility, freshness, support)

def test_supported_evidence_answers():
    assert select_action(QueryContext("q", evidence=[ev()])).action == Action.ANSWER

def test_ambiguous_query_asks():
    assert select_action(QueryContext("q", ambiguous=True, evidence=[ev()])).action == Action.ASK

def test_conflict_verifies():
    assert select_action(QueryContext("q", evidence=[ev(True,sid="A"),ev(False,sid="B")])).action == Action.VERIFY

def test_no_evidence_abstains():
    assert select_action(QueryContext("q")).action == Action.ABSTAIN

def test_high_stakes_abstains():
    assert select_action(QueryContext("q", high_stakes=True, evidence=[ev()])).action == Action.ABSTAIN

def test_stale_evidence_verifies():
    assert select_action(QueryContext("q", evidence=[ev(freshness=.2)])).action == Action.VERIFY

def test_invalid_score_rejected():
    with pytest.raises(ValueError):
        ev(relevance=1.5)
