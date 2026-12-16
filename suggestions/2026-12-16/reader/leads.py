from scan import *
import re
seen=set()
for p in E.values():
 if not (p/'report.md').exists():continue
 for line in (p/'report.md').read_text().splitlines():
  if not re.search(r'now (?:gives?|works?|return|pass|correct|produces?|computes?|yield|evaluat|raise|finish)|no longer|cannot reproduce|already (?:fixed|correct|pass|gives)|now fixed|passed on master|did not reproduce|could not reproduce|works on master|correct on master|now on master|now succeeds',line,re.I):continue
  for i in re.findall(r'#(\d{4,5})\b',line):
   n=int(i)
   if n in idx and op(n) and idx[n]['type']=='issue' and n not in E and n not in seen:
    print(n, p.name,idx[n]['title'][:66],line[line.index('#'+i):][:110]);seen.add(n)
