# 17979: 3D irrational numbers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17979](https://github.com/sympy/sympy/issues/17979) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2019-11-29 |
| **Updated** | 2019-12-05 |

## Body

Hello,  I am trying to find intersections of some lines. But the way i do it i keep having irrational 3d points if the line are not straight. Could you please help me fix it?
My code is here:
```
for i in range((len(list_aday))-1):
    for j in range(i+1,len(list_aday)):
        c=(intersection(Segment(list_aday[i][0],list_aday[i][1],),Segment(list_aday[j][0],list_aday[j][1])))
        if c!=[]and c not in list_aday_updated:
            list_aday_updated.append(c)
print(list_aday_updated)
```
My output is : [[Point3D(15, 100, 0)], [Point3D(15, 2630873562090074527311274627/60591416032633487500000000, 0)], .... I have to fix that long number.
