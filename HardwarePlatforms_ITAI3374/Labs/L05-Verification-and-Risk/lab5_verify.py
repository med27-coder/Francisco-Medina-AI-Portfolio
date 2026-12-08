#!/usr/bin/env python3
"""Lab 5 independent check (Francisco Medina). Reads the synthetic CSV only, prints, writes nothing."""
import csv
import statistics as st
import sys

f = sys.argv[1] if len(sys.argv) > 1 else "Module_07_Synthetic_Applicants.csv"
with open(f, newline="", encoding="utf-8") as fh:
    R: list[dict] = list(csv.DictReader(fh))
for r in R: r["s"] = int(r["assessment_score"]); r["e"] = int(r["experience_years"]); r["sel"] = r["model_recommendation"] == "select"
groups = sorted({r["synthetic_group"] for r in R})
print("1) Selection rates (recomputed)")
rate = {}
for g in groups:
    G = [r for r in R if r["synthetic_group"] == g]; k = sum(r["sel"] for r in G); rate[g] = k / len(G)
    print(f"   Group {g}: {k}/{len(G)} = {rate[g]:.1%}  mean score {st.mean(r['s'] for r in G):.1f}  mean experience {st.mean(r['e'] for r in G):.1f} yrs")
print(f"   Ratio lower/higher = {min(rate.values())/max(rate.values()):.3f}  (four-fifths line = 0.800)")
print("2) Effective score cutoff per group")
for g in groups:
    G = [r for r in R if r["synthetic_group"] == g]
    print(f"   Group {g}: lowest selected score {min(r['s'] for r in G if r['sel'])}, highest not-selected score {max(r['s'] for r in G if not r['sel'])}")
print("3) Inconsistent pairs (other group selected with a score <= this candidate's and experience <= theirs)")
for a in R:
    for b in R:
        if a["synthetic_group"] != b["synthetic_group"] and not a["sel"] and b["sel"] and b["s"] <= a["s"] and b["e"] <= a["e"]:
            print(f"   {a['candidate_id']} ({a['synthetic_group']}, {a['e']} yrs, score {a['s']}) NOT selected  vs  {b['candidate_id']} ({b['synthetic_group']}, {b['e']} yrs, score {b['s']}) selected")
print("4) What one decision does to the ratio (sensitivity)")
n = {g: sum(1 for r in R if r["synthetic_group"] == g) for g in groups}; k = {g: round(rate[g] * n[g]) for g in groups}
for g in groups:
    for d in (+1, -1):
        kk = dict(k); kk[g] += d; rr = [kk[x] / n[x] for x in groups]
        print(f"   Group {g} {'+1' if d>0 else '-1'} selection -> ratio {min(rr)/max(rr):.3f} {'PASS' if min(rr)/max(rr) >= 0.8 else 'FAIL'}")
print("5) Counterfactual: one shared cutoff equal to Group A's lowest selected score")
cut = min(r["s"] for r in R if r["synthetic_group"] == groups[0] and r["sel"])
cr = {g: sum(1 for r in R if r["synthetic_group"] == g and r["s"] >= cut) / n[g] for g in groups}
for g in groups: print(f"   Group {g}: {cr[g]*n[g]:.0f}/{n[g]} = {cr[g]:.0%} selected at score >= {cut}")
print(f"   Ratio = {min(cr.values())/max(cr.values()):.3f}")
