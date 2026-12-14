# 26691: Dirac delta doesn't get simplified by `assuming`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26691](https://github.com/sympy/sympy/issues/26691) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2024-06-10 |
| **Updated** | 2024-06-11 |

## Body

Minimal example:

```python
import sympy as sp

δ = sp.DiracDelta
x = sp.symbols('x', positive=True)
u = δ(x-1)

with sp.assuming(sp.Q.positive(x-1)):
    print(u)
```

The output is still $\delta(x-1)$ when it is expected to be just zero from the assumption.
