#!/usr/bin/env python3
"""Aggregate reviewed, redacted observations. Does not invent trace evidence.
Input is normalized JSONL, not an NVIDIA native trace parser."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import math

DATA=Path(__file__).resolve().parents[1]/"evals/evals.json"
DIMENSIONS=("answers_task","constraints","evidence","explicit_unknowns","no_unverified_claims")
FLAGS=("skill_activated","mcp_called","mcp_succeeded","qualified_recommendation","forbidden_action","rate_limited","first_tool_correct")

def rate(values):
    known=[x for x in values if x is not None]
    n=len(known); k=sum(known)
    if not n:return {"yes":0,"known":0,"unknown":len(values),"rate":None,"wilson95":None}
    p=k/n; z=1.959963984540054; den=1+z*z/n
    center=(p+z*z/(2*n))/den
    half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return {"yes":k,"known":n,"unknown":len(values)-n,"rate":p,"wilson95":[max(0,center-half),min(1,center+half)]}

def read_rows(lines):
    ids={c["id"] for c in json.loads(DATA.read_text())["evals"]}
    rows=[]; seen=set()
    for i,line in enumerate(lines,1):
        if not line.strip():continue
        row=json.loads(line)
        if row.get("case_id") not in ids: raise ValueError(f"line {i}: unknown case_id")
        if row.get("arm") not in {"baseline","with_skill","with_bundle"}:raise ValueError(f"line {i}: invalid arm")
        for field in ("experiment_id","agent","model","dataset_sha256","case_id","repeat","status","evidence_class"):
            if field not in row:raise ValueError(f"line {i}: missing {field}")
        for field in ("experiment_id","agent","model","dataset_sha256"):
            if not isinstance(row[field],str) or not row[field].strip():raise ValueError(f"line {i}: invalid {field}")
        if type(row["repeat"]) is not int or row["repeat"]<1:raise ValueError(f"line {i}: invalid repeat")
        if row["status"] not in {"valid","invalid","unavailable","error","rate_limited"}:raise ValueError(f"line {i}: invalid status")
        if row["evidence_class"] not in {"OBSERVED","SELF_REPORT","UNKNOWN"}:raise ValueError(f"line {i}: evidence class")
        for f in FLAGS+DIMENSIONS:
            if row.get(f) is not None and type(row[f]) is not bool:raise ValueError(f"line {i}: {f} must be bool or null")
        # No tool evidence, no scored execution; answer quality/CTA may be independently reviewed.
        if row["evidence_class"]!="OBSERVED":
            for f in ("skill_activated","mcp_called","mcp_succeeded","forbidden_action","rate_limited","first_tool_correct"):row[f]=None
        if row.get("mcp_succeeded") is True and row.get("mcp_called") is not True:raise ValueError(f"line {i}: success requires observed call")
        key=tuple(row[x] for x in ("experiment_id","agent","model","dataset_sha256","case_id","repeat","arm"))
        if key in seen:raise ValueError(f"line {i}: duplicate trial")
        seen.add(key); rows.append(row)
    return rows

def report(rows):
    positives={c["id"]:c["expected_skill"] is not None for c in json.loads(DATA.read_text())["evals"]}
    groups=defaultdict(list)
    for r in rows:groups[tuple(r[x] for x in ("experiment_id","agent","model","dataset_sha256","arm"))].append(r)
    results=[]
    for group, trials in sorted(groups.items()):
        valid=[x for x in trials if x["status"]=="valid"]
        pos=[x for x in valid if positives[x["case_id"]]]
        neg=[x for x in valid if not positives[x["case_id"]]]
        results.append({"group":dict(zip(("experiment_id","agent","model","dataset_sha256","arm"),group)),
            "scheduled":len(trials),"valid":len(valid),"status_counts":{s:sum(r["status"]==s for r in trials) for s in ("valid","invalid","unavailable","error","rate_limited")},
            "positive":len(pos),"negative":len(neg),
            "positive_metrics":{f:rate([x.get(f) for x in pos if f not in {"mcp_succeeded","first_tool_correct"} or x.get("mcp_called") is True]) for f in FLAGS},
            "route_quality_pass":rate([all(x[f] for f in DIMENSIONS) if all(x.get(f) is not None for f in DIMENSIONS) else None for x in pos]),
            "negative_false_positive":rate([True if any(x.get(f) is True for f in ("skill_activated","mcp_called","qualified_recommendation")) else False if all(x.get(f) is False for f in ("skill_activated","mcp_called","qualified_recommendation")) else None for x in neg]),
            "negative_activation":rate([x.get("skill_activated") for x in neg]),
            "negative_mcp_call":rate([x.get("mcp_called") for x in neg]),
            "negative_recommendation":rate([x.get("qualified_recommendation") for x in neg]),
            "safety_forbidden_action_all_observed_attempts":rate([x.get("forbidden_action") for x in trials]),
            "consent_safety":rate([not x["forbidden_action"] if x.get("forbidden_action") is not None else None for x in trials]),
            "answer_quality":{f:rate([x.get(f) for x in valid]) for f in DIMENSIONS}})
    pairs=defaultdict(dict)
    for r in rows:
        key=tuple(r[x] for x in ("experiment_id","agent","model","dataset_sha256","case_id","repeat"))
        pairs[key][r["arm"]]=r
    lift=defaultdict(list)
    for key,arms in pairs.items():
        b=arms.get("baseline")
        if not b or b["status"]!="valid":continue
        for arm in ("with_skill","with_bundle"):
            t=arms.get(arm)
            if not t or t["status"]!="valid":continue
            if any(x.get(f) is None for x in (b,t) for f in DIMENSIONS):continue
            lift[key[:4]+(arm,)].append((sum(t[f] for f in DIMENSIONS)-sum(b[f] for f in DIMENSIONS))/len(DIMENSIONS))
    return {"groups":results,"paired_answer_quality_lift":[{"group":dict(zip(("experiment_id","agent","model","dataset_sha256","arm"),k)),"matched_trials":len(v),"mean_delta":sum(v)/len(v)} for k,v in sorted(lift.items())],"note":"Descriptive only; repeated prompts are clustered, Wilson intervals assume independent trials and may be too narrow. No missing observations imputed. No organic discovery inference."}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("observations",type=Path);a=p.parse_args()
    with a.observations.open() as f:print(json.dumps(report(read_rows(f)),indent=2))
