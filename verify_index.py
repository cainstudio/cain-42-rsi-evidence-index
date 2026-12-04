#!/usr/bin/env python3
import json, sys
from pathlib import Path
H=Path(__file__).resolve().parent
def main():
    failures=[]
    idx=json.loads((H/"index.json").read_text())
    cap1=json.loads((H/"data/cap1.json").read_text())
    cap2=json.loads((H/"data/cap2.json").read_text())
    a1=json.loads((H/"data/arc1.json").read_text())
    a2=json.loads((H/"data/arc2.json").read_text())
    claim=json.loads((H/"data/name_claim.json").read_text())
    fr=json.loads((H/"data/frontier_run.json").read_text())
    cmp_=json.loads((H/"data/arc_compare.json").read_text())
    if abs(cap1["pooled_rates"]["128"]["GROW"]-1.0)>1e-9: failures.append("cap1 growth128")
    if abs(cap1["pooled_rates"]["64"]["ADMIT"]-1.0)>1e-9: failures.append("cap1 admit64")
    if abs(cap2["pooled_rates"]["160"]["ADMIT"]-1.0)>1e-9: failures.append("cap2 admit160")
    if abs(cap2["pooled_rates"]["256"]["GROW"]-1.0)>1e-9: failures.append("cap2 grow256")
    if a1["test_exact_solved"]!=10: failures.append("arc1")
    if a2["test_exact_solved"]!=0: failures.append("arc2")
    if claim["verdict"]!="AGI_RSI_SUPERORGANISM_NOT_SUPPORTED_BY_EVIDENCE": failures.append("claim verdict")
    if fr["status"]!="BLOCKED_CREDIT" or fr["benchmark_score"] is not None: failures.append("frontier run")
    if cmp_["status"]!="DESCRIPTIVE_NOT_A_BENCHMARK": failures.append("sonnet vs dsl")
    seen={e["id"] for e in idx["entries"]}
    for need in ("EXP-3","CAP-1","CAP-2","ARC-AGI","NAME-CLAIM","FRONTIER-RUN","SONNET-VS-DSL","ARC-LEDGER","SCORING-BUG","RETENTION","SIA-DISCOVERY","SUPERORGANISM-LOOP","DECISION-GOV","REAL-WORKLOAD","NAME-EVIDENCE","COGNITIVE-ORGANISM"):
        if need not in seen: failures.append("missing "+need)
    print(json.dumps({"entries":len(seen),"cap1_growth128":cap1["pooled_rates"]["128"]["GROW"],
                      "cap2_admit160":cap2["pooled_rates"]["160"]["ADMIT"],"arc1":f"{a1['test_exact_solved']}/{a1['total_tasks']}",
                      "arc2":f"{a2['test_exact_solved']}/{a2['total_tasks']}","claim":claim["verdict"],"fails":failures},indent=1))
    print("PASS" if not failures else "FAIL")
    return 0 if not failures else 1
if __name__=="__main__": sys.exit(main())
