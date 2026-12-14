# 6719: kbins unordered=00 could be better

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6719](https://github.com/sympy/sympy/issues/6719) |
| **State** | open |
| **Labels** | `Bug`, `Performance`, `imported` |
| **Opened** | 2013-02-07 |
| **Updated** | 2021-11-19 |

## Body

I just posted code at http://stackoverflow.com/questions/5360220/how-to-split-a-list-into-pairs-in-all-possible-ways/14739406#14739406 that shows how to generate all possible pairs (regardless of the parity of the input list length). It's a lot faster to do it this way than to use kbins with the ordered=00 option and then filter the results.  So this issue is just a note that generating unordered results could probably be optimized a bit.

```
>>> t=time();ok = list(all_pairs(range(10)));time()-t
0.014999866485595703
>>> kb = kbins(range(10),5,0)
>>> t=time();no = [k for k in kb if all(len(p) <= 2 for p in k)];time()-t
0.76400017738342285
>>> len(ok), len(no)
(945, 945)
```

Original issue for #6719: http://code.google.com/p/sympy/issues/detail?id=3620
Original author: https://code.google.com/u/117933771799683895267/

