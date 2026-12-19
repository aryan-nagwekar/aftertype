"""Reproduce the scripted distance repair without a model call."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'studies/handoffs'))
from checkpoint import facts, check
from checker import check as validate

task = SimpleNamespace(brief='Return the distance between x and y.',
    source=lambda expr:'def distance(x, y):\n    return '+expr,
    original='x + y', failed='x - y', public=[(2,5,3),(5,2,3)])
state = facts(task)
print(json.dumps(state, indent=2))
assert state['evidence']==['(2, 5) expected 3, got -3']
assert not validate(state,json.dumps(dict(state,evidence=[])))['accepted']
handoff=validate(state,json.dumps(state))
assert handoff['accepted'] and len(handoff['retained'])==6
print('Verified',*handoff['retained'])
assert not check('abs(x - y)',task.public)
print('abs(x - y) passed both examples')
