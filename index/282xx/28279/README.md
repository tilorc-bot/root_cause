# 28279: SymPy blocks on certain log to integer calculations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28279](https://github.com/sympy/sympy/issues/28279) |
| **State** | open |
| **Labels** | `core`, `core.evalf` |
| **Opened** | 2025-08-01 |
| **Updated** | 2025-08-11 |

## Body

Dear SymPy developers, I've found the following issue with SymPy version 1.14.0 on Python 3.12.10 running on an Apple Silicon M2 Pro with 16 MB.

I'm trying to submit a sequence to the Online Encyclopedia of Integer Series (https://oeis.org/draft/A385248) and I´m generating the elements with SymPy.

This is the code I use:

```python
from sympy import Rational, log, sqrt # uses symbolic computation
phi = (1+sqrt(5))/2
def a(n): return 1 if n==0 else  int(2**n *log(phi)/log(10)-Rational(1, 2)*log(5)/log(10))+1
```

It works quite quickly and precisely even for large values of n (say 10000). However, if I try to calculate a(857) it fails.

I noticed this when trying to generate a listing of values from 0 to 1000:

```python
for i in range(0,1000+1):
    print(f"{i} {a(i)}")
```

It blocks on number 857, and so it did when doing it in reverse (with `range(1000,-1,-1)`). It does not depend on previously calculated numbers, as calculating directly a(857) also locks.

I also found that a(1025), a(1254), a(1466), a(1499), a(1839), a(1905), a(1940), a(1974), a(2069), a(2397), a(2998), a(3092), a(3240), a(3245), a(3327), a(3358), a(3371), a(3380), a(3419), a(3602), a(3671), a(3833), a(3968), a(4092), a(4184), a(4215), a(4284), a(4399), a(4748), a(4833), and a(4920) also cause the same issue.

Did not test beyond a(5000), hopefully that is enough to diagnose what is going on.

I also was told that SymPy version 1.12 locked on a(108), but could not reproduce that myself as I did not have that version available, but I would guess it is probably the same issue.

Could you please help me?
