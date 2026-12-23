"""Run with PYTHONPATH=src python RSPACE_check.py from
https://github.com/selva-git1982/rspace-compliance-framework
commit 5f4d80117d3d1b0ebc28a5f0739823086d218fcf. Standard library only."""
from itertools import product
from collections import Counter
import sqlite3,sys
from rspace.engine import evaluate,verify_evidence
from rspace.evaluation import baseline_decision
names='authorization encryption integrity lineage validation_approval audit_trail'.split()
db=sqlite3.connect(':memory:')
query="""SELECT CASE WHEN ?='rspace-demo-v1' AND ? IS 1 AND ? IS 1 AND ? IS 1
AND ? IS 1 AND ? IS 1 AND ? IS 1 THEN 'RELEASE' ELSE 'BLOCK' END"""
counts=Counter()
for v in ('rspace-demo-v1','other'):
 for states in product((True,False,None),repeat=6):
    controls={k:x for k,x in zip(names,states) if x is not None}
    run=dict(run_id='fixture',controls=controls,policy_version=v)
    ref=db.execute(query,(v,*states)).fetchone()[0]
    d=evaluate(run)
    counts[v,ref,d.decision,baseline_decision(run)]+=1
    if not verify_evidence(d.evidence,d.evidence_sha256): raise ValueError('original')
    for field,value in [('run_id','other'),('decision','BLOCK' if d.decision=='RELEASE' else 'RELEASE'),('policy_version_observed','changed')]:
        if verify_evidence({**d.evidence,field:value},d.evidence_sha256): raise ValueError(field)
print(sys.version,sqlite3.sqlite_version,counts)
from rspace.advanced import evaluate_dataset,multi_seed
from rspace.scenarios import scenario_dataset
from statistics import mean
print(evaluate_dataset(scenario_dataset(1000,seed=42,fault_rate=.2))['limited_baseline'])
rows=multi_seed(sizes=[10000],rates=[.5])
for name in sorted(set(r['method'] for r in rows)):
 print(name,mean(r['recall'] for r in rows if r['method']==name))
assert counts==Counter({('rspace-demo-v1','BLOCK','BLOCK','BLOCK'):702,('other','BLOCK','BLOCK','BLOCK'):702,('other','BLOCK','BLOCK','RELEASE'):27,('rspace-demo-v1','BLOCK','BLOCK','RELEASE'):26,('rspace-demo-v1','RELEASE','RELEASE','RELEASE'):1})
print("1458 originals verified; 4374 changed records rejected.")
print(evaluate_dataset(scenario_dataset(1000,seed=42,fault_rate=.2))['rspace'])
import csv
from pathlib import Path
with (Path(__import__('rspace').__file__).resolve().parents[2] / 'results/advanced_runs.csv').open() as f:
    original={(int(r['seed']),r['method']):r for r in csv.DictReader(f)
              if int(r['jobs'])==10000 and float(r['fault_rate'])==0.5}
assert len(rows)==len(original)==90
with open('recall.csv','w',newline='') as f:
    out=csv.writer(f)
    out.writerow(['seed','method','faults','recall'])
    for r in rows:
        ref=original[r['seed'],r['method']]
        assert all(int(ref[k])==r[k] for k in ('tp','tn','fp','fn'))
        assert abs(float(ref['recall'])-r['recall'])<1e-12
        out.writerow([r['seed'],r['method'],r['tp']+r['fn'],r['recall']])
from rspace.scenarios import scenario_run
for fault,label in [('lineage','fail'),('missing_lineage','unknown'),('unapproved_policy','pass')]:
    d=evaluate(scenario_run(1,fault))
    assert d.decision=='BLOCK' and d.evidence['control_outcomes']['lineage']==label
    assert d.evidence['policy_version_approved']==(fault!='unapproved_policy')
    print(fault,label,d.decision,d.risk_percent)
