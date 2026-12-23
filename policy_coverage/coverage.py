"""Enumerate every check subset and test a minimal witness suite."""
import csv
from itertools import product
from collections import Counter
from rspace.advanced import ALL_CHECKS, ablated_decision
from rspace.scenarios import FAULTS, scenario_run
from rspace.engine import evaluate

def fixture(values, approved):
    return dict(run_id='case',policy_version='rspace-demo-v1' if approved else 'other',
                controls={k:v for k,v in zip(ALL_CHECKS[:-1],values) if v is not None})

cases=[fixture(v,b) for v in product((True,False,None),repeat=6) for b in (True,False)]
faults=[scenario_run(i,f) for i,f in enumerate(FAULTS)]
witnesses=[scenario_run(i,f) for i,f in enumerate((*ALL_CHECKS[:-1],'unapproved_policy'))]
assert all(evaluate(r).decision=='BLOCK' for r in faults+witnesses)
assert sum(evaluate(r).decision=='RELEASE' for r in cases)==1
summary=Counter()
with open('coverage.csv','w',newline='') as file:
    out=csv.writer(file)
    out.writerow(['retained','extra_releases','missed_fault_types','missed_witnesses'])
    for mask in product((0,1),repeat=7):
        kept=[k for k,m in zip(ALL_CHECKS,mask) if m]
        def releases(records):
            return sum(ablated_decision(r,kept)=='RELEASE' for r in records)
        extra=releases(cases)-1
        missed=releases(faults)
        hits=releases(witnesses)
        assert extra==3**(6-sum(mask[:6]))*2**(1-mask[6])-1
        assert hits==7-sum(mask)
        assert [int(ablated_decision(r,kept)=="BLOCK") for r in witnesses]==list(mask)
        summary[sum(mask),missed]+=1
        out.writerow(['|'.join(kept),extra,missed,hits])
print('Counts by (retained checks, missed fault types)',sorted(summary.items()))
