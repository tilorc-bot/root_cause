# 16030: RuntimeError: cannot release un-acquired lock

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16030](https://github.com/sympy/sympy/issues/16030) |
| **State** | open |
| **Labels** | `core.cache` |
| **Opened** | 2019-02-20 |
| **Updated** | 2019-04-30 |

## Body

I have multi threads which requires checking 2 segments whether they are `disjoint`. However, it keeps having exception `RuntimeError: cannot release un-acquired lock`.

At line `criss_cross = np.array([not line_select.is_disjoint(line) for line in line_match])`, `line_select` is a segment, `line_match` is a list of segments. When I remove `sympy` and use our home-made disjoint function, no exception happens. I could not figure out why `sympy` cause exception here. Any idea?

Note that no segment object are shared among threads.

sympy version: 1.3

```
  criss_cross = np.array([not line_select.is_disjoint(line) for line in line_match])
  File "condamanager/lib/python2.7/site-packages/sympy/sets/sets.py", line 135, in is_disjoint
    return self.intersect(other) == S.EmptySet
  File "condamanager/lib/python2.7/site-packages/sympy/sets/sets.py", line 109, in intersect
    return Intersection(self, other)
  File "condamanager/lib/python2.7/site-packages/sympy/sets/sets.py", line 1216, in __new__
    args = list(ordered(args, Set._infimum_key))
  File "condamanager/lib/python2.7/site-packages/sympy/core/compatibility.py", line 668, in ordered
    for v in d[k]:
  File "condamanager/lib/python2.7/site-packages/sympy/core/compatibility.py", line 668, in ordered
    for v in d[k]:
  File "condamanager/lib/python2.7/site-packages/sympy/core/compatibility.py", line 649, in ordered
    d[f(a)].append(a)
  File "condamanager/lib/python2.7/site-packages/sympy/core/compatibility.py", line 502, in default_sort_key
    return item.sort_key(order=order)
RuntimeError: cannot release un-acquired lock
```
