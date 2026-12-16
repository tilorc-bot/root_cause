from scan import *
import re
for n in sorted(set(E)|{i['issue'] for l in L.values() for i in l}):
 if not op(n):continue
 a=read(n)
 refs=[]
 for j,p in enumerate(a.split('--- comment id=')):
  role=re.search('author_association[:=] *"?(\\w+)',p)[1]
  r=sorted({i for i in re.findall('(?:#|issues/|pull/)([0-9]{4,5})\\b',p) if i!=str(n)})
  if r:refs.append(('body' if not j else role[:2])+','.join(r))
 print(n,len(a),*refs,idx[n]['title'][:64] if n not in E else '')
