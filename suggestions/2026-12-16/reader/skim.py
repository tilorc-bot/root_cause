from scan import *
import re
for n in map(int,sys.argv[1:]):
 s=read(n).split('---\n',2)[-1]
 print('====',n,idx[n]['title'])
 for j,p in enumerate(s.split('--- comment id=')):
  if j: print(p[:p.index(' created')],end=' ');p=p.split('\n',1)[1]
  p=p.strip()
  print(p[:int(os.environ.get('N','450'))],('...'+p[-100:] if len(p)>int(os.environ.get('N','450')) else '') if not j else '', ' '.join(re.findall('.{0,30}(?:#\\d{4,}|issues/\\d+|dupl|related|same as|see also).{0,40}',p,re.I)))
 with open('read.txt','a') as f: print(n,file=f)
