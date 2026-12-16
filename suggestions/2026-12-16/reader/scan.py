import json,os,sys
from pathlib import Path
from collections import Counter,defaultdict
T=Path(os.environ['T'])
idx={x['number']:x for x in map(json.loads,open(T/'index.jsonl'))}
def path(n):return T/f'items/{n//10000:02}/{n//100%100:02}/{n}.txt'
def read(n):return path(n).read_text()
E={int(p.name):p for p in sorted(Path("cat/entries").glob('[0-9]*'))}
V={n:json.loads((p/'triage.json').read_text()) for n,p in E.items()}
L={n:json.loads((p/'cause.json').read_text())['same_cause_as'] for n,p in E.items() if (p/'cause.json').exists()}
def op(n):return idx[n]['state']=='open'
def label(n):return str(n)+('' if op(n) else 'c')+('/'+str(idx[n]['comments']) if idx[n]['comments'] else '')
if __name__=='__main__':
 if sys.argv[1:]:
  for n in map(int,sys.argv[1:]):
   print(read(n))
   with open('read.txt','a') as f: print(n,file=f)
 else:
  print(Counter((idx[n]['state'],v['verdict']) for n,v in V.items()))
  for n,v in V.items():
   print(label(n),v['verdict'] if n not in L else '',idx[n]['title'], ' '.join(({'duplicate':'*','same-cause':'~',None:'?'}[i.get('kind')]+label(i['issue'])) for i in L.get(n,[]) if op(i['issue'])))
  print(Counter((m['check'].split('/')[0],m['with_fix'],m['result']) for m in map(json.loads,open('cat/measurements.jsonl')) if m['job']=='cross-check'))
