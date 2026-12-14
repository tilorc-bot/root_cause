# 26012: sum_of_squares is slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26012](https://github.com/sympy/sympy/issues/26012) |
| **State** | open |
| **Labels** | `solvers.diophantine` |
| **Opened** | 2023-12-22 |
| **Updated** | 2023-12-24 |

## Body

When requesting solutions in terms of positive values, the `sum_of_squares` could be improved. One possibility is
```python
def sos3(N):
    N = as_int(N)
    if N < 1:
        return
    if (r:=red(N))%8 == 7 or r in forb:
        return
    L = max(1, isqrt(N//3))
    H = max(1, isqrt(N-2))
    if (m:=N%4) in (1,2):
        step = 1
    else:
        step = 2
        if (p:=m%2) != (L%4)%2:
            L += 1
        if p != (H%4)%2:
            H -= 1
    for B in range(H, L - 1, -step):
        S = N - B**2
        if not is_square(S):
            # we know the number cannot be written as (0, sqrt(S))
            # so the following is a quick test -- limited by
            # factoring -- to see if it is even possible to write
            # as a sum of squares. We could remove 2s from S since
            # (2**e)%4 != 3 but will just let factorint handle it
            if any(p%4==3 and e%2 for p,e in factorint(S).items()):
                continue
        # S is a square that *might* be writable as a sum of squares
        # or is a non-square that *can* be written as a sum of positive
        # squares
        assert S > 1
        j = B
        while j > 0:
            if is_square((r:=S - j**2)):
                ir = isqrt(r)
                if ir > j:
                    break
                if ir:
                    yield ir, j, B
            j -= 1
```
Comparisons:
```python
from sympy.solvers.diophantine.diophantine import sum_of_squares
>>> t=time();ok=list(sum_of_squares(10**8+1,3));time()-t
116.50864934921265
>>> t=time();ok1=list(sos3(10**8+1));time()-t
33.39133858680725

>>> t=time();next(sum_of_squares(10**8+1,3));time()-t
(5672, 5791, 5856)
1.7211723327636719
>>> t=time();next(sos3(10**8+1));time()-t
(20, 140, 9999)
0.04200434684753418
```

The ability to get *any* value via next is where the implementation is really painful in the current `sum_of_squares` (1.7 vs 0.04 seconds).
