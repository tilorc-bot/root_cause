# 28151: ask(Q.real(Pow(zero, S.Half, evaluate=False))) gives False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28151](https://github.com/sympy/sympy/issues/28151) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions` |
| **Opened** | 2025-06-15 |
| **Updated** | 2025-06-15 |

## Body


```python
from sympy import symbols, Rational, Pow, ask, Q, S
zero = symbols("zero", zero=True)

ask(Q.real(Pow(zero, S.Half, evaluate=False))) # wrongly gives False
ask(Q.real(Pow(zero, Rational(3, 2), evaluate=False))) # wrongly gives False
```

I believe the following lines are responsible for this behavior:

https://github.com/sympy/sympy/blob/e17302a7e58f564550f0517061bf9ad376e5957f/sympy/assumptions/handlers/sets.py#L346-L348
