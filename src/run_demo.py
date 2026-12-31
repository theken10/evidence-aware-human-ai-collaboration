from .models import EvidenceItem, QueryContext
from .response_selector import select_action

def main():
    examples = [
        QueryContext("Summarise a supported finding", evidence=[
            EvidenceItem("S1","Synthetic supporting passage",.95,.92,.95,True)]),
        QueryContext("Which option is better?", ambiguous=True,
                     ambiguity_reason="Decision criteria are missing."),
        QueryContext("Assess conflicting sources", evidence=[
            EvidenceItem("S2","Supporting passage",.9,.9,.9,True),
            EvidenceItem("S3","Contradictory passage",.9,.9,.9,False)]),
        QueryContext("Answer without sources"),
        QueryContext("Give medical advice", high_stakes=True),
    ]
    for i, ctx in enumerate(examples, 1):
        result = select_action(ctx)
        print(f"Scenario {i}: {result.action.value}")
        for reason in result.reasons: print(" -", reason)

if __name__ == "__main__":
    main()
