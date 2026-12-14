# 27486: recognize nested sums of 1 in concrete summations/enumerations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27486](https://github.com/sympy/sympy/issues/27486) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2025-01-17 |
| **Updated** | 2025-05-09 |

## Body

The summation over nondecreasing indices could use more specialized evaluation if these sorts of sums seem important enough.
```
>>> from sympy.functions.combinatorial.numbers import nC
>>> from sympy import *
>>> from sympy.abc import i,j,k,n

>>> Sum(1, [(i,1,n),(j,i,n),(k,j,n)][::-1])
  n     n     n    
 ___   ___   ___   
 ╲     ╲     ╲     
  ╲     ╲     ╲    
  ╱     ╱     ╱   1
 ╱     ╱     ╱     
 ‾‾‾   ‾‾‾   ‾‾‾   
i = 1 j = i k = j  
```
This is just `C(n+3-1,3)`
```
>>> _.subs(n,10).doit(),nC(10+3-1,3)
(220, 220)
```
Creation via Sum becomes very slow as the number of sums increases. The following routine can be used to evaluate the sum over nondecreasing sequences on nondecreasing upper limits:
```python
from sympy.functions.combinatorial.numbers import nC
saw = {} # or memoize
def enum(*ranges,_=1):
    """return Sum(1, [(i,1,a),(j,i,b),(k,j,c)...][::-1]) given a,b,c as non-decreasing positive integers."""
    length = lambda i: i[1]-i[0]+1
    if all(type(i) is int for i in ranges):
        if ranges in saw:
            return saw[ranges]
        k=ranges
        ranges = [(1,i) for i in sorted(ranges) if i > 1]
        if not ranges:
            return 1
        tot=0
        b = ranges[0][1] + 1
        for take in range(1, len(ranges)+1):
            t=enum(*[ranges[0]]*take,*[(b,i[1]) for i in ranges[take:]])
            tot += t
        saw[k] = tot
        return tot
    assert all(type(i) is tuple and len(i)==2 for i in ranges)
    if not ranges:
        return 1  # the empty set
    if len(ranges) ==1:
        return length(ranges[0])
    if len(ranges) == 2:
        nominal_size = prod(length(i) for i in ranges)
        if ranges[0][1] < ranges[1][0]:
            return nominal_size
        assert ranges[0][0]==ranges[1][0]
        return nominal_size - n(length(ranges[0]), 2)
    if ranges[0][0]==ranges[0][1]:
        return enum(*ranges[1:])
    if all(i==ranges[0] for i in ranges):
        h = length(ranges[0])
        w = len(ranges)
        return nC(h+w-1,w)
    # handle the special recursive case that allows us to
    # start over
    if all(i[0]==ranges[0][0] for i in ranges):
        return enum(*[length(i) for i in ranges])
    # handle one of the recursive foms
    take = 1
    while ranges[take] == ranges[0]:
        take += 1
    assert ranges[0][1] < ranges[take][0],ranges
    assert all(i[0] == ranges[take][0] for i in ranges[take:])
    return n(length(ranges[0]) + take - 1, take)*enum(*[length(i) for i in ranges[take:]])


The indices can all be different
```
>>> t=time();enum(*range(1,100)),time()-t
(227508830794229349661819540395688853956041682601541047340, 3.3169519901275635)
```
or the same
```
>>> t=time();enum(*[100]*99),time()-t
(22750883079422934966181954039568885395604168260154104734000, 0.012596845626831055)
```
[or any nondecreasing sequence](https://math.stackexchange.com/q/2394159/122921)
```
>>> enum(2,3,4,5)
42
>>> enum(3000, 4000, 5000, 6000)
42911759625750
```
Maybe this is too specialized. Someone more familiar with combinatorics or statistical mechanics might have an opinion.
