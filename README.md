# CAIN-42 — RSI evidence index

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

One index for the new, executed RSI evidence. Every number below is in `index.json` and is re-checked by `verify_index.py` against the published result files in `data/`.

| ID | Question | Runs | Result | Status | Repo |
|---|---|---:|---|---|---|
| EXP-3 | can held-out admission repair an incomplete library? | 20,000 | ADMIT **1.000** vs BASE8 0.526, 2× 0.689 | four hypotheses supported | [link](https://github.com/cainstudio/cain-42-rsi-exp-003) |
| CAP-1 | capacity 8–128 over 56 behaviours | 75,000 | growth **1.000 at 128**; admission 1.000 at 64 vs 0.633 | capacity is the constraint | [link](https://github.com/cainstudio/cain-42-rsi-capacity) |
| CAP-2 | capacity 32–512 over 160 behaviours | 126,000 | admission **1.000 at 160**; growth 1.000 at 256 | **PARTIAL** (H3 seed-dependent) | [link](https://github.com/cainstudio/cain-42-rsi-capacity-scaling) |
| ARC-AGI | frontier external benchmark | 520 | ARC-AGI-1 **10/400 (2.5%)**; ARC-AGI-2 **0/120** | not AGI | [link](https://github.com/cainstudio/cain-42-benchmark-arc-agi) |
| NAME-CLAIM | is CAIN-42 an AGI–RSI superorganism? | 0 | five declared criteria fail | **NOT supported** | [link](https://github.com/cainstudio/cain-42-agi-rsi-claim-audit) |
| FRONTIER-RUN | Sonnet 5.5 on ARC-AGI-1, $3.19 balance | 150 | 68 answered, 82 credit-blocked, **29/34 parseable exact**; 29/150 lower bound | **BLOCKED_CREDIT_CORRECTED** | [link](https://github.com/cainstudio/cain-42-arc-credit-run-2026-12-04) |
| SONNET-VS-DSL | same 150 tasks, model vs local DSL | 300 | Sonnet 29/34; E280 DSL 4/150 at $0 | descriptive, not a ranking | [link](https://github.com/cainstudio/cain-42-arc-sonnet-vs-dsl) |
| ARC-LEDGER | every ARC-AGI-1 result, scoped | 950 | 2/400, 3/400, 10/400 full; Sonnet 29/150 lower bound | mixed scopes | [link](https://github.com/cainstudio/cain-42-arc-results-ledger) |
| SCORING-BUG | why the run recorded 0 | 34 | buggy **0**, fixed **29** | corrected | [link](https://github.com/cainstudio/cain-42-arc-scoring-bug) |
| REPLICATION | clean-clone verifiers | 6 repos | **6/6 PASS** | record-level | [link](https://github.com/cainstudio/cain-42-rsi-replication-2026-12-04) |
| RETENTION | RTR-1..8 sealed bundles | 11 | capacity/retention evidence | mirror | [link](https://github.com/cainstudio/cain-42-retention-rsi) |
| SIA-DISCOVERY | SIA line sealed bundles | 22 | allocation/discovery evidence | mirror | [link](https://github.com/cainstudio/cain-42-rsi-discovery-line) |
| SUPERORGANISM-LOOP | SML-1..2 | 2 | loop efficiency evidence | mirror | [link](https://github.com/cainstudio/cain-42-superorganism-loop-evidence) |
| DECISION-GOV | decision-line sealed bundles | 9 | manifests/registries/proxy constraints | mirror | [link](https://github.com/cainstudio/cain-42-decision-governance-line) |
| REAL-WORKLOAD | real data/code sealed bundles | 4 | enforcement on real inputs | mirror | [link](https://github.com/cainstudio/cain-42-real-workload-evidence) |
| NAME-EVIDENCE | name docket sealed bundles | 2 | the name claim record | mirror | [link](https://github.com/cainstudio/cain-42-name-evidence-line) |
| COGNITIVE-ORGANISM | organism sealed bundles | 11 | curriculum/composition/receipts | mirror | [link](https://github.com/cainstudio/cain-42-cognitive-organism-line) |

## What the evidence supports

- **Capacity is the binding constraint** in a constructed loop: below the number of distinct behaviours, capability collapses; at that capacity, verified admission reaches the ceiling; blind growth needs behaviours + distractors.
- **Held-out admission beats uncurated growth** when the library is incomplete.
- **ARC-AGI capability is 2.5%** on the official ARC-AGI-1 evaluation with the project's object-centric DSL — real, reproducible, and nowhere near AGI.

## What it does not support

- AGI, true RSI, or "maximum intelligence". The name claim fails all five declared criteria; 0 external attestations.
- Generalisation beyond constructed membership tasks. ARC is the external check, and 2.5% is the honest number.

## Reproduce

```bash
python3 verify_index.py   # PASS
```

The index is record-level: it checks the published result files, not a re-execution of every study. Each linked repo carries its own rows, verifier and signature.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
