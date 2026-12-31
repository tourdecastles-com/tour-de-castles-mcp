#!/usr/bin/env python3
"""Pinned TdC evaluation entrypoint. No live production endpoint or credentials."""
import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "evals"
VERSION = "1.5.0"
def run(cmd, **kwargs):
    print("+", " ".join(map(str,cmd)), flush=True)
    return subprocess.run(list(map(str,cmd)), check=False, **kwargs).returncode

def cli():
    version=importlib.metadata.version("skillevaluator")
    if version != VERSION:
        raise SystemExit(f"Install skillevaluator=={VERSION}; found {version}")
    executable=shutil.which("skillevaluator")
    if not executable: raise SystemExit("Activate the evaluation venv.")
    return executable

def stage(dest, source, lane):
    target=dest / ("tourdecastles" if lane=="skill" else "tour-de-castles")
    skill=source/"skills/tourdecastles"
    if lane=="skill":
        shutil.copytree(skill,target,ignore=shutil.ignore_patterns("evals","__pycache__"))
    else:
        shutil.copytree(skill,target/"skills/tourdecastles",ignore=shutil.ignore_patterns("evals","__pycache__"))
        shutil.copy2(source/"plugin.json",target/"plugin.json")
        # Never stage the actual remote MCP manifests or runtime AGENTS.md.
        (target/"mcp.json").write_text(json.dumps({"$schema":"https://agent-plugins.org/schemas/1.0.0/mcp.schema.json","mcpServers":{"tour-de-castles":{"type":"stdio","command":"python3","args":["/workspace/input/mock_mcp.py"]}}},indent=2))
    evaldir=target/"evals"
    evaldir.mkdir()
    for name in ("evals.json","config.yml","EVAL.md"):
        shutil.copy2(DATA/name,evaldir/name)
    shutil.copytree(DATA/"files",evaldir/"files",ignore=shutil.ignore_patterns("__pycache__"))
    if lane=="skill":
        # Same fixture tool exposure in both arms. No remote endpoints.
        shutil.copytree(DATA/"environment",evaldir/"environment")
    else:
        cases=json.loads((evaldir/"evals.json").read_text())
        for case in cases["evals"]:
            case["decoy_tools"]=["MCP:tour-de-castles/confirm_trip_credits","MCP:tour-de-castles/save_plan"]
            if case["expected_skill"] is None:
                case["decoy_tools"]=["MCP:tour-de-castles/*"]
            elif case["id"] in {"w10-id","w10-empty","w10-hidden"}:
                case["expected_tools"]=["MCP:tour-de-castles/search_places"]
            elif case["id"]=="w10-offer":
                case["acceptable_tools"]=["MCP:tour-de-castles/plan_trip","MCP:tour-de-castles/plan_destination_day"]
        (evaldir/"evals.json").write_text(json.dumps(cases,ensure_ascii=False,indent=2)+"\n")
    return target

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def validate(s):
    with tempfile.TemporaryDirectory(prefix="tdc-eval-") as work:
        target=stage(Path(work),ROOT,"skill")
        status=run([s,"tier3","validate",target,"--strict"])
        bundle=stage(Path(work),ROOT,"bundle")
        bundle_status=run([s,"validate",bundle,"--type","plugin","--tiers","1","--checks","schema","--no-probe-mcp","-r","cli"])
        return int(bool(status or bundle_status))

def static(s,out):
    out.mkdir(parents=True,exist_ok=True)
    # Bind exported report metadata to the tested inputs.
    if any(out.iterdir()): raise SystemExit("Use a new empty static output directory")
    manifest={"skillSha256":sha(ROOT/"skills/tourdecastles/SKILL.md"),"datasetSha256":sha(DATA/"evals.json"),"pluginSha256":sha(ROOT/"plugin.json")}
    # Continue after each failure, but retain failing exit status.
    steps=[
        ("quality",[s,"quality-check",ROOT/"skills/tourdecastles","-r","cli,json,markdown","-o",out/"quality"]),
        ("harness_skill",[s,"harness-check",ROOT/"skills/tourdecastles","--json",out/"harness-skill.json"]),
        ("harness_plugin",[s,"harness-check",ROOT,"--json",out/"harness-plugin.json"]),
        ("tier1_skill",[s,"validate",ROOT/"skills/tourdecastles","--tiers","1","--no-llm","-r","cli,json,markdown","-o",out/"tier1-skill"]),
        ("tier1_plugin",[s,"validate",ROOT,"--type","plugin","--tiers","1","--no-llm","--no-probe-mcp","-r","cli,json,markdown","-o",out/"tier1-plugin"]),
    ]
    statuses={name:run(cmd) for name,cmd in steps}
    statuses["dataset"]=validate(s)
    (out/"exit-codes.json").write_text(json.dumps(statuses,indent=2)+"\n")
    (out/"input-manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
    return int(any(statuses.values()))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    subs=parser.add_subparsers(dest="action",required=True)
    subs.add_parser("validate")
    p=subs.add_parser("static");p.add_argument("--out",type=Path,required=True)
    p=subs.add_parser("live")
    p.add_argument("--lane",choices=["skill","bundle"],default="skill")
    p.add_argument("--source",type=Path,default=ROOT,help="Checkout containing tested Skill/plugin version.")
    p.add_argument("--source-revision",required=True,help="Exact commit SHA of tested checkout; verify manually if exported.")
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--agent",choices=["codex","claude-code","opencode"],required=True)
    p.add_argument("--model",required=True)
    p.add_argument("--attempts",type=int,default=2,choices=range(1,6))
    p.add_argument("--case",action="append",default=[])
    p.add_argument("--max-agent-tokens",type=int,required=True)
    p.add_argument("--max-judge-calls",type=int,required=True)
    p.add_argument("--ack-isolated-egress",action="store_true",help="Operator verified model-only network egress, provider quota and no TdC credentials.")
    p=subs.add_parser("compare");p.add_argument("--lane",choices=["skill","bundle"],default="skill");p.add_argument("--out",type=Path,required=True);p.add_argument("--current",required=True);p.add_argument("--prior",required=True)
    a=parser.parse_args()
    s=cli()
    if a.action=="validate": return validate(s)
    out=a.out.resolve()
    if out==ROOT or ROOT in out.parents: parser.error("--out must be outside repository (no reports or traces committed)")
    if a.action=="static": return static(s,out)
    if a.action=="compare":
        with tempfile.TemporaryDirectory(prefix="tdc-eval-") as work:
            target=stage(Path(work),ROOT,a.lane)
            return run([s,"tier3","compare-versions",target,"--current",a.current,"--prior",a.prior,"--results-dir",out,"--json"])
    if not a.ack_isolated_egress: parser.error("Live run requires independently verified egress firewall and provider budget. See docs/evaluation.md.")
    if min(a.max_agent_tokens,a.max_judge_calls)<=0: parser.error("Positive budget caps required")
    if not shutil.which("docker"): parser.error("Docker unavailable; local mode intentionally disabled")
    if not any(os.environ.get(k) for k in ("NVIDIA_API_KEY","OPENAI_API_KEY","ANTHROPIC_API_KEY")):
        parser.error("No supported model credential configured; no live evaluation was run")
    if run(["docker","info","--format","{{.ServerVersion}}"]): parser.error("Docker unavailable")
    source=a.source.resolve()
    rev=subprocess.run(["git","-C",str(source),"rev-parse","HEAD"],capture_output=True,text=True)
    if rev.returncode==0:
        if rev.stdout.strip()!=a.source_revision:parser.error("--source-revision differs from checkout HEAD")
        if subprocess.run(["git","-C",str(source),"diff","--quiet","HEAD","--","skills/tourdecastles","plugin.json"]).returncode:parser.error("Skill/plugin has uncommitted changes")
    if source==out or source in out.parents: parser.error("Output must be outside tested checkout")
    out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="tdc-eval-") as work:
        target=stage(Path(work),source,a.lane)
        if a.lane=="skill" and run([s,"tier3","validate",target,"--strict"]): return 1
        if a.lane=="bundle" and run([s,"validate",target,"--type","plugin","--tiers","1","--checks","schema","--no-probe-mcp","-r","cli"]): return 1
        manifest={"evaluator":VERSION,"lane":a.lane,"source_revision":a.source_revision,"dataset_sha256":sha(DATA/"evals.json"),"fixture_sha256":sha(DATA/"files/travel_evidence.json"),"mock_sha256":sha(DATA/"files/mock_mcp.py"),"skill_sha256":sha(source/"skills/tourdecastles/SKILL.md"),"agent":a.agent,"model":a.model,"attempts":a.attempts,"cases":a.case,"max_agent_tokens":a.max_agent_tokens,"max_judge_calls":a.max_judge_calls}
        import datetime
        name="run-intent-"+datetime.datetime.now(datetime.UTC).strftime("%Y%m%dT%H%M%S%f")+".json"
        (out/name).write_text(json.dumps(manifest,indent=2)+"\n")
        count=len(json.loads((DATA/"evals.json").read_text())["evals"])
        cmd=[s,"tier3","evaluate" if a.lane=="skill" else "evaluate-plugin",target,"--env-mode","docker","--agents",a.agent,"--agent-model",a.agent+"="+a.model,"--n-attempts",a.attempts,"--no-stop-on-pass","--n-concurrent","1","--max-attempts-total",count*2*a.attempts,"--max-agent-tokens",a.max_agent_tokens,"--max-judge-calls",a.max_judge_calls,"--results-dir",out]
        if a.lane=="bundle":cmd.extend(["--plugin-load","wrapper","--no-probe-mcp","--trial-retries","0"])
        for case in a.case:cmd.extend(["--case",case])
        return run(cmd)

if __name__=="__main__":sys.exit(main())
