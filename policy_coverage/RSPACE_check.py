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
rows=multi_seed(sizes=[100],rates=[.1])
for name in sorted(set(r['method'] for r in rows)):
 print(name,mean(r['recall'] for r in rows if r['method']==name))
assert counts==Counter({('rspace-demo-v1','BLOCK','BLOCK','BLOCK'):702,('other','BLOCK','BLOCK','BLOCK'):702,('other','BLOCK','BLOCK','RELEASE'):27,('rspace-demo-v1','BLOCK','BLOCK','RELEASE'):26,('rspace-demo-v1','RELEASE','RELEASE','RELEASE'):1})
print("1458 originals verified; 4374 changed records rejected.")
print(evaluate_dataset(scenario_dataset(1000,seed=42,fault_rate=.2))['rspace'])
