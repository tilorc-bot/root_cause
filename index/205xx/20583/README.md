# 20583: is_polynomial incorrect for functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20583](https://github.com/sympy/sympy/issues/20583) |
| **State** | open |
| **Labels** | `Wrong Result`, `core`, `polys` |
| **Opened** | 2020-12-11 |
| **Updated** | 2020-12-17 |

## Body

```
>>> exp(f(x)).is_polynomial(f(x))
True
```

You also get results like

```
>>> exp(f(x)).is_polynomial(x + 1)
True
```

It should error is the symbols are not symbols. This is probably related to Poly allowing arbitrary expressions as generated, in which case, if it is, this may not be easy to fix. 
