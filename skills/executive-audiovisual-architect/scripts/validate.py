#!/usr/bin/env python3
"""Validate a portable manifest structurally; does not authenticate evidence/media."""
import json, math, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
WEIGHTS=json.loads((ROOT/'rubrics'/'weights.json').read_text())
STATUSES={'confirmed','hypothesis','target','simulation','unverifiable'}
RIGHTS={'authorized','pending','unknown'}
def validate(m):
    if not isinstance(m,dict) or m.get('schema_version')!=1: raise ValueError('schema_version')
    d=m.get('duration_seconds')
    if type(d) not in (int,float) or not math.isfinite(d) or d<=0: raise ValueError('duration')
    if not isinstance(m.get('scenes'),list) or not m['scenes']: raise ValueError('scenes')
    end=0; ids=set(); p0=False; p1=False
    for s in m['scenes']:
        if not isinstance(s,dict) or not isinstance(s.get('id'),str) or not s['id'] or s['id'] in ids: raise ValueError('scene id')
        ids.add(s['id'])
        a,b=s.get('start'),s.get('end')
        if any(type(v) not in (int,float) or not math.isfinite(v) for v in (a,b)) or abs(a-end)>0.001 or b<=a: raise ValueError('scene timing gap/overlap')
        end=b
        if s.get('claim_status') not in STATUSES or type(s.get('disclosure')) is not bool or s.get('rights') not in RIGHTS: raise ValueError('scene status')
        if s['claim_status']!='confirmed' and not s['disclosure']: p0=True
        if s['rights']!='authorized': p0=True
        if not isinstance(s.get('source'),str) or not s['source'].strip(): p1=True
    if abs(end-d)>0.001: raise ValueError('duration mismatch')
    scores=m.get('scores')
    if not isinstance(scores,dict) or set(scores)!=set(WEIGHTS) or any(type(n) is not int or not 0<=n<=5 for n in scores.values()): raise ValueError('scores')
    c=m.get('checks')
    if not isinstance(c,dict) or set(c)!={'essential_complete','p0','p1'} or any(type(v) is not bool for v in c.values()): raise ValueError('checks')
    if m.get('audio') not in {'none','music','voice','mix'} or m.get('captions') not in {'ready','pending','not_applicable'} or m.get('placement') not in {'standalone','embedded','linked','pending'}: raise ValueError('delivery status')
    if m['audio'] in {'voice','mix'} and m['captions']!='ready': p1=True
    complete=c['essential_complete'] and m['placement']!='pending'
    points=sum(WEIGHTS[k]*scores[k] for k in WEIGHTS)/5
    state='READY' if points>=90 else 'CONDITIONAL' if points>=75 else 'NOT READY' if points>=50 else 'REBUILD'
    if p0 or c['p0']: state='BLOCKED'
    elif not complete: state='PROVISIONAL'
    elif (p1 or c['p1']) and state=='READY': state='CONDITIONAL'
    return {'score':points,'state':state,'structural_only':True,'inferred_p0':p0,'inferred_p1':p1}
if __name__=='__main__':
    try: print(json.dumps(validate(json.loads(Path(sys.argv[1]).read_text())),ensure_ascii=False))
    except (ValueError,KeyError,IndexError,OSError,TypeError) as e: print(f'Invalid: {e}',file=sys.stderr);sys.exit(2)
