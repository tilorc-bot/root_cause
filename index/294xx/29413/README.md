# 29413: `ask(a + 1 > a, Q.extended_real(a))` wrongly gives True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29413](https://github.com/sympy/sympy/issues/29413) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions`, `core.relational` |
| **Opened** | 2026-03-14 |
| **Updated** | 2026-06-21 |

## Body

```python
from sympy import ask, Q, oo
from sympy.abc import a

print(ask(a + 1 > a, Q.extended_real(a))) # True instead of None

print((oo + 1) > oo) # correctly gives False
```

It's a bit counter intuitive, but when `a` is *extended real* rather real, `a + 1 > a` can be false in the case where a=oo or a=-oo. 
