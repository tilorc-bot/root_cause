# 19774: evalf() doesn't evaluate terms in an exponential

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19774](https://github.com/sympy/sympy/issues/19774) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2020-07-14 |
| **Updated** | 2021-08-24 |

## Body

```
>>> exp(x/2).evalf()
exp(x/2)
```

it should give `exp(0.5*x)`.
