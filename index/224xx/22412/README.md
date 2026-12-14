# 22412: Multiple subs in Succession or Iterable inside subs in different orders would fail in critical cases involving 0/oo

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22412](https://github.com/sympy/sympy/issues/22412) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-11-03 |
| **Updated** | 2021-11-10 |

## Body

I discovered this while dealing with issue #17528, which I guess could be easily solved once we can correct this .
Multiple subs in Succession or Iterable inside subs in different orders would fail in critical cases like Division/Multiplication by `0/oo`
See following examples 
```
from sympy import *
n, m=symbols('n m')
a, b=symbols('a b')
>>> binomial( n, m).subs([( m, 0), ( n, -1 )]) # Correct answer
1
>>> binomial(n, m).subs([(n, -1), (m, 0)])
zoo
>>> cos(m/n).subs(m, 0).subs(n, 0)
1
>>> cos(m/n).subs(n, 0).subs(m, 0)
nan
>>> (sin(m)*csc(n)).subs(m,0).subs(n, 0)
0
>>> (sin(m)*csc(n)).subs(n,0).subs(m, 0)
nan
>>> (log(b/a)).subs(a, 0).subs(b, 0)
nan
>>> (log(b/a)).subs(b, 0).subs(a, 0) 
zoo
```
I could imagine how sympy conveniently substitutes the values for the first argument , simplifies it and then substitutes the second value in the new expression . I did a shallow read through the code and currently didn't find any code patch to catch these cases leading to wrong answers  mathematically .
