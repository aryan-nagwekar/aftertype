"""Validate six facts against trusted state. Never run candidate source."""
import json
from checkpoint import TONE

FIELDS=('goal','original','current','evidence','public_cases','next_step')

def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out:
            raise ValueError('duplicate key')
        out[k]=v
    return out

def check(expected,text,mode='tolerant'):
    if mode not in ('strict','tolerant') or set(expected)!=set(FIELDS):
        raise ValueError('bad mode or checkpoint')
    tolerant=mode=='tolerant'
    try:
        obj=json.loads(text,object_pairs_hook=unique if tolerant else dict)
        if not isinstance(obj,dict):raise ValueError()
    except (ValueError,TypeError,RecursionError):
        return dict(accepted=False,issues=['invalid JSON or duplicate field'],retained=[],rules=[])
    rules=[]
    goal=obj.get('goal')
    if tolerant and isinstance(goal,str):
        # Enumerate permitted whole values. Never truncate at an arbitrary heading.
        base=expected['goal']
        for suffix,label in [('',None),('\nsolution.py','filename'),
                             ('\nsolution.py\n'+expected['original'],'filename and source')]:
            if goal.rstrip(' \t\r\n')==base+suffix:
                if label:rules.append(label)
                if goal!=base+suffix:rules.append('trailing whitespace')
                obj['goal']=base
                break
    issues=['extra '+k for k in sorted(set(obj)-set(expected))]
    kept=[]
    for k in FIELDS:
        if k not in obj:
            issues.append('missing '+k)
        elif obj[k]!=expected[k] or (tolerant and json.dumps(obj[k])!=json.dumps(expected[k])):
            issues.append('changed '+k)
        else:
            kept.append(k)
    if any(prefix.casefold() in text.casefold() for prefix in TONE['F']):
        issues.append('tone leak')
    return dict(accepted=not issues,issues=issues,retained=kept,rules=rules)
