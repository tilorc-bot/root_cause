# 30324: `refine(x - y > 0, Q.nonnegative(x) & Q.negative(y)` should be `True`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30324](https://github.com/sympy/sympy/issues/30324) |
| **State** | open |
| **Labels** | `assumptions`, `assumptions.refine` |
| **Opened** | 2026-08-23 |
| **Updated** | 2026-09-04 |

## Body

Consider this: 

```python
import sympy
>>> from sympy import Q, Symbol, refine
>>> x = Symbol("x")
>>> y = Symbol("y")
>>> assumptions = Q.nonnegative(x) & Q.negative(y)
>>> refine(x - y > 0, assumptions)
x - y > 0
>>> refine(x - y >= 0, assumptions)
True
>>> 
```

`refine(x - y > 0)` should be `True`, like it is for `refine(x - y >=0`. 

_Context:_ 

I noticed this in implementing Mathics3's `Refine[]` and trying the Mathematica example: 

```mathematica
Assuming[x >= 0 && y < 0, 
 If[TrueQ[Refine[x - y > 0]], Refine[Sqrt[x^2 y^2]], 0]]
```

from its [Refine](https://reference.wolfram.com/language/ref/Refine.html) documentation. 

---

Thanks for sympy. Mathics3 couldn't do the things it does without it.

