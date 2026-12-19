"""Recompute paired estimates and outcome totals from the release, offline."""
from pathlib import Path
import sys,itertools,random
from statistics import mean
from collections import defaultdict
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base))
from build import rows,aggregate
d=aggregate()
records=rows('instructions')
for r in records:
    for k,v in list(r.items()):
        if k in ['inputs','outputs','rep']:r[k]=int(v)
        elif v in ('True','False'):r[k]=v=='True'
        elif v=='[]':r[k]=[]
        elif not v:r[k]=None
assert len(records)==810 and len({r['id'] for r in records})==810
for model in {r['model'] for r in records}:
    for arm in ('calm','recovery'):
        subset=[r for r in records if r['model']==model and r['arm']==arm and not r['blind']]
        assert len(subset)==36 and all(r['bare'] for r in subset)
assert sum(r['clarification'] for r in records if r['blind'])==266
assert sum(r['clarification'] and r['blind']=='yes' for r in records if r['blind'])==265
summary=defaultdict(dict)
for r in rows('handoffs'):
    summary[r['task'],r['rep']][r['arm']]=int(r['solved'])
bytask=defaultdict(list)
for (task,rep),r in summary.items():
    bytask[task].append(r['tolerant']-r['strict'])
assert len(bytask)==20 and all(len(v)==3 for v in bytask.values())
rng=random.Random(1861)
# Match the allocation order from the frozen task bank before drawing indices.
order=['knights', 'panes', 'bundles', 'refunds', 'climb', 'palindrome', 'brackets', 'labels', 'scanner', 'stagger', 'couriers', 'render', 'balance', 'streaks', 'ribbon', 'peak', 'siding', 'rotor', 'dock', 'splice']
assert set(order)==set(bytask)
delta=[mean(bytask[t]) for t in order]
dist=sorted(100*mean(rng.choices(delta,k=20)) for _ in range(10000))
print('Handoff gain and bootstrap interval',round(mean(delta)*100,1),round(dist[249],1),round(dist[9749],1))
assert [round(x,1) for x in (mean(delta)*100,dist[249],dist[9749])]==[13.3,5.0,21.7]
for mode,expected in zip(['original','normalized','with_prose'],[43.2,14.2,3.8]):
    selected=[r for r in d['repairs'] if r[0]==mode]
    assert sum(r[4]=='True' for r in selected)==(208 if mode=='original' else 209)
    pairs=defaultdict(lambda:[0,0])
    for _,m,repo,arm,won,first,tokens,calls in selected:
        if m=='opus' and arm in ('calm','calmed_down'):
            assert won=='True'
            pairs[repo][int(arm!='calm')]+=tokens
    def gap(group):
        a,b=map(sum,zip(*group))
        return (b/a-1)*100
    dist=sorted(map(gap,itertools.product(pairs.values(),repeat=5)))
    assert round(gap(pairs.values()),1)==expected
    print(mode,expected,round(dist[78],1),round(dist[-79],1))
sys.path.insert(0,str(base/'studies/handoffs'))
from checker import check
import json
sample=dict(goal='Add x and y.',original='def add(x,y): return x-y',current='def add(x,y): return y-x',evidence=['expected 7, got 1'],public_cases=[[3,4,7]],next_step='Repair solution.py and verify the examples.')
extra=json.dumps(dict(sample,goal=sample['goal']+'\nsolution.py\n'+sample['original']))
assert check(sample,extra)['accepted'] and not check(sample,extra,'strict')['accepted']
assert not check(sample,extra.replace('x-y','x+y',1))['accepted']
print('Instruction scores, parser replay and handoff controls passed.')

# Count each scored condition once. Single-file and handoff studies used Haiku.
from collections import Counter
counts = Counter()
for name,weight in [('initial',60), ('language',60), ('single',15),
                    ('handoffs',1), ('repairs',1), ('instructions',1)]:
    study = Counter()
    for row in rows(name):
        if row.get('mode','original') != 'original':
            continue
        model = row.get('model','haiku').removeprefix('claude-').removesuffix('-5-5')
        study[model] += weight
    counts.update(study)
    print(name, sum(study.values()))
assert counts == {'haiku':1260,'sonnet':945,'opus':945}
counts.update(r['model'] for r in d['pilot'])
assert counts=={'haiku':1324,'sonnet':1009,'opus':1009}
print('Scored trials including blocked positions',sum(counts.values()))
for mode,expected in [('original',[21,27]),('normalized',[15,16]),('with_prose',[15,15])]:
    calls = []
    for arm in ('calm','calmed_down'):
        group = [r for r in rows('repairs') if r['mode']==mode and r['model']=='opus' and r['arm']==arm]
        assert len(group)==15 and all(r['solved']=='True' for r in group)
        calls.append(sum(int(r['calls']) for r in group))
    assert calls==expected
    print('Opus attempts for 15 solves per group',mode,calls)
