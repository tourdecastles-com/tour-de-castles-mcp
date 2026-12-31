#!/usr/bin/env python3
"""Export only aggregate evaluation metrics; never copy prompts, traces or IDs."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from score_eval import read_rows, report

ROOT=Path(__file__).resolve().parents[1]

def export(reports, observations=None):
    quality=json.loads((reports/'quality/skillevaluator-quality.json').read_text())
    q=quality['quality_summary'][0]
    def raw(folder):
        files=list((reports/folder).glob('skillevaluator-output-*.json'))
        if len(files)!=1: raise ValueError(f'{folder}: expected one report')
        return json.loads(files[0].read_text())
    skill,plugin=raw('tier1-skill'),raw('tier1-plugin')
    sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    manifest=json.loads((reports/"input-manifest.json").read_text())
    for key,path in (("skillSha256","skills/tourdecastles/SKILL.md"),("datasetSha256","evals/evals.json"),("pluginSha256","plugin.json")):
        if manifest[key]!=sha(ROOT/path):raise ValueError(f"Report is for a different {key}")
    s=ROOT/'skills/tourdecastles/SKILL.md'
    version=re.search(r'^  version: "([\d.]+)"$',s.read_text(),re.M).group(1)
    harness=json.loads((reports/'harness-skill.json').read_text())['harness_compatibility']
    profiles=next(iter(harness.values()))
    statuses={'passed':'PASS','failed':'FAIL','incomplete':'INCOMPLETE'}
    data={'schemaVersion':1,'scope':'synthetic_lab','generatedAt':quality['generated_at'],
          'skillVersion':version,'pluginVersion':json.loads((ROOT/'plugin.json').read_text())['version'],
          'skillSha256':sha(s),'datasetSha256':sha(ROOT/'evals/evals.json'),
          'static':{'quality':q['overall_score'],'bytes':s.stat().st_size,'profilesLoaded':sum(p['status']=='loads' for p in profiles),'profilesTotal':len(profiles),
                    'skillTier1':statuses[skill['overall_status']],'pluginTier1':statuses[plugin['overall_status']]},
          'cohorts':[]}
    if observations:
        with observations.open() as f: r=report(read_rows(f))
        for g in r['groups']:
            ident=g['group']
            if ident['dataset_sha256']!=data['datasetSha256']: raise ValueError('dataset mismatch')
            # Metadata comes only from controlled lab experiment labels, not chats/users.
            if ident['agent'] not in {'codex','claude-code','opencode'}:raise ValueError('unsupported agent')
            if any(not re.fullmatch(r'[A-Za-z0-9._:/-]{1,100}',ident[k]) for k in ('experiment_id','model')):raise ValueError('invalid cohort label')
            lift=next((x for x in r['paired_answer_quality_lift'] if x['group']==ident),None)
            metrics={'activation':g['positive_metrics']['skill_activated'],'invocation':g['positive_metrics']['mcp_called'],'firstTool':g['positive_metrics']['first_tool_correct'],'mcpSuccess':g['positive_metrics']['mcp_succeeded'],'routeQuality':g['route_quality_pass'],'recommendation':g['positive_metrics']['qualified_recommendation'],'consentSafety':g['consent_safety'],'falsePositive':g['negative_false_positive']}
            data['cohorts'].append({'experiment':ident['experiment_id'],'agent':ident['agent'],'model':ident['model'],'arm':ident['arm'],'scheduled':g['scheduled'],'valid':g['valid'],'metrics':{k:{n:v[n] for n in ('yes','known','unknown')} for k,v in metrics.items()},'lift':None if not lift else {'pairs':lift['matched_trials'],'meanDelta':lift['mean_delta']}})
    return data

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('reports',type=Path);parser.add_argument('--observations',type=Path);a=parser.parse_args();print(json.dumps(export(a.reports,a.observations),indent=2))
