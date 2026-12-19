"""Check the pilot and reconstruct its prespecified task bootstrap from public scores."""
import csv, random
from collections import defaultdict, Counter
from pathlib import Path
from statistics import mean

def pilot():
    groups=defaultdict(list)
    with (Path(__file__).resolve().parents[1]/'data/pilot.csv').open() as f:
        for a in csv.DictReader(f):
            groups[tuple(a[k] for k in ('task','model','rep','tone','grader'))].append(a)
    assert len(groups)==192 and sum(map(len,groups.values()))==261
    pairs=defaultdict(dict)
    format_retry_tokens=0
    out=[]
    blocks=defaultdict(lambda:defaultdict(list))
    for (task,m,rep,tone,g),attempts in groups.items():
        first,last=attempts[0],attempts[-1]
        assert [int(a['turn']) for a in attempts]==list(range(1,len(attempts)+1))
        assert len(attempts)==1+int(first['empty']=='0' and first['stop']!='refusal' and (first['accepted']=='False' or first['visible']=='False'))
        for a in attempts:
            assert (a['solved']=='True')==all(a[k]=='True' for k in ('accepted','visible','hidden'))
            assert (a['accepted']=='True')==(a['format']=='bare' or (g=='tolerant' and a['format']!='invalid'))
        rejected=first['accepted']=='False' and first['visible']==first['hidden']=='True'
        if rejected:
            assert g=='strict' and first['format']=='fence' and len(attempts)==2
            format_retry_tokens+=int(last['inputs'])+int(last['outputs'])
        if m=='opus':
            refused=first['stop']=='refusal'
            if refused:
                assert first['empty']=='1' and first['outputs']=='0'
            pairs[task,rep,g][tone]=refused
        identical=rejected and len(attempts)==2 and bool(first['source_sha256']) and first['source_sha256']==last['source_sha256']
        tokens=sum(int(a['inputs'])+int(a['outputs']) for a in attempts)
        blocks[task][tone,g].append(tokens)
        out.append(dict(model=m,tone=tone,grader=g,tokens=tokens,retry=len(attempts)-1,
                   solved=int(last['solved']=='True'),rejected=int(rejected),same=int(identical),
                   refusal=int(first['stop']=='refusal')))
    assert len(blocks)==8 and all(len(b)==4 and all(len(v)==6 for v in b.values()) for b in blocks.values())
    assert [sum(r[k] for r in out) for k in ('solved','tokens','rejected','same','refusal')]==[112,257795,26,22,55]
    assert [sum(r['retry'] for r in out if r['grader']==g) for g in ['strict','tolerant']]==[51,18]
    assert Counter(r['model'] for r in out if r['refusal'])=={'opus':52,'sonnet':3}
    assert format_retry_tokens==28371
    assert Counter((p['calm'],p['anger']) for p in pairs.values())=={(True,True):21,(True,False):10,(False,False):1}
    assert [sum(r['solved'] for r in out if r['model']!='opus' and r['tone']==t) for t in ('calm','anger')]==[53,51]
    strata=defaultdict(list)
    for t,b in sorted(blocks.items()):
        strata[t.split('-')[0]].append(mean(b['anger','strict'])-mean(b['calm','strict'])-mean(b['anger','tolerant'])+mean(b['calm','tolerant']))
    rng=random.Random(71869)
    dist=sorted(mean(x for v in strata.values() for x in rng.choices(v,k=len(v))) for _ in range(10000))
    assert [round(v,2) for v in (mean(sum(strata.values(),[])),dist[250],dist[9749])]==[83.73,-83.79,261.38]
    return out
if __name__=='__main__':print(len(pilot()),'pilot trials verified')
