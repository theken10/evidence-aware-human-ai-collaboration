import json
from pathlib import Path
from src.models import EvidenceItem, QueryContext
from src.response_selector import select_action

def main():
    path = Path(__file__).resolve().parents[1] / "datasets" / "synthetic_scenarios.json"
    scenarios = json.loads(path.read_text(encoding="utf-8"))
    matched = 0
    print("SYNTHETIC POLICY CHECK — not a model-performance claim")
    for item in scenarios:
        evidence = [EvidenceItem(**e) for e in item["evidence"]]
        ctx = QueryContext(item["query"], item["ambiguous"], evidence=evidence,
                           high_stakes=item["high_stakes"])
        action = select_action(ctx).action.value
        ok = action == item["expected_action"]
        matched += int(ok)
        print(f"{item['scenario_id']}: expected={item['expected_action']} predicted={action} match={ok}")
    print(f"Scenario matches: {matched}/{len(scenarios)}")
    print("Authored synthetic cases only; not a representative benchmark.")

if __name__ == "__main__":
    main()
