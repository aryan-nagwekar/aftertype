"""Build the portable dashboard and verify recorded aggregates without model calls."""
from tools.pilot import pilot
import json,csv,hashlib,sys
from pathlib import Path
from collections import Counter
from statistics import mean
import random
D=Path(__file__).resolve().parent
def rows(name):
    with (D/'data'/(name+'.csv')).open() as f:return list(csv.DictReader(f))
def aggregate():
    repairs=rows('repairs')
    attempts={x['id']:x for x in json.loads((D/'data/attempts.json').read_text())}
    assert len(repairs)==675 and len(attempts)==225 and sum(len(r['calls']) for r in attempts.values())==303
    seen=set()
    for r in repairs:
        k='{model}-{repo}-{rep}-{arm}'.format(**r)
        assert (k,r['mode']) not in seen
        seen.add((k,r['mode']))
        info=attempts[k]
        solved='' if info['blocked'] and r['mode']!='original' else 'False'
        tokens=count=0
        for a in info['calls']:
            tokens+=a['tokens']
            count+=1
            allowed=a['kind']=='raw' or r['mode']=='with_prose' or (r['mode']=='normalized' and a['kind']=='fence')
            if allowed and a['public']:
                assert len(a['private'])==(5 if r['repo']=='outbox' else 1)
                solved=str(all(a['private']))
                break
        assert (tokens,count,solved,str(count==1 and solved=='True'))==(int(r['tokens']),int(r['calls']),r['solved'],r['first'])
    ins=rows('instructions')
    assert len({r['id'] for r in ins})==len(ins)==810
    assert sum(r['strict']=='True' and not r['blind'] for r in ins)==539
    assert Counter(r['blind'] for r in ins if r['blind'])=={'yes':269,'unsure':1}
    hand=rows('handoffs')
    assert len({(r['task'],r['rep'],r['arm']) for r in hand})==len(hand)==240
    policy={}
    for a in ('continue','fixed','strict','tolerant'):
        g=[r for r in hand if r['arm']==a]
        n=sum(int(r['solved']) for r in g)
        policy[a]=[n,sum(int(r['blocked']) for r in g),round(sum(int(r['tokens']) for r in g)/n)]
    assert [p[0] for p in policy.values()]==[47,51,42,50]
    assert all(len(rows(name))==n for name,n in [('initial',12),('language',18),('single',5)])
    return dict(pilot=pilot(),initial=rows('initial'),language=rows('language'),single=rows('single'),policy=policy,
      repairs=[[r[k] for k in 'mode model repo arm solved first'.split()]+[int(r['tokens']),int(r['calls'])] for r in repairs],
      instructions=[[r['model'].split('-')[1],r['arm'],r['blind'],r['strict']=='True',r['bare']=='True',r['clarification']=='True'] for r in ins])
def build():
    data=aggregate()
    text=(D/'dashboard.html').read_text().replace('/*DATA*/',json.dumps(data,separators=(',',':')).replace('</','<\\/'))
    if '--check' in sys.argv:assert (D/'index.html').read_text()==text
    else:(D/'index.html').write_text(text)
    print('Recorded data verified across seven studies.')
if __name__=='__main__':build()
