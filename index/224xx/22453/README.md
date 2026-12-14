# 22453: interactions between infinite quantities (zoo + I*oo, etc...)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22453](https://github.com/sympy/sympy/issues/22453) |
| **State** | open |
| **Labels** | `core.numbers` |
| **Opened** | 2021-11-09 |
| **Updated** | 2022-04-07 |

## Body

```python
>>> zoo+oo
nan
>>> zoo+oo*I
zoo + oo*I
>>> _+ oo
nan
```
`zoo` could be `+/-1 +/- I*oo`, `+/-oo +/- I*oo`, or `+/-oo +/- I`. I'm not sure why adding `oo` should give nan and not `I*oo`.

cf #2633, #17701
