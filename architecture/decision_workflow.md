# Decision workflow

```mermaid
flowchart TD
 A[User query] --> B[Check ambiguity]
 B -->|Material ambiguity| C[ASK]
 B -->|Clear enough| D[Inspect evidence]
 D --> E[Assess relevance, credibility, freshness, conflict]
 E -->|No or unsupported evidence| F[ABSTAIN]
 E -->|Conflicting or incomplete| G[VERIFY]
 E -->|Checks pass| H[ANSWER]
 C --> I[Human review]
 F --> I
 G --> I
 H --> I
 I --> J[Record outcome and evaluate]
```
