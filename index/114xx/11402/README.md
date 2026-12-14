# 11402: pointwise differentiation for Piecewise is wrong

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11402](https://github.com/sympy/sympy/issues/11402) |
| **State** | open |
| **Labels** | `Wrong Result`, `calculus`, `functions.elementary.piecewise` |
| **Opened** | 2016-07-16 |
| **Updated** | 2021-06-02 |

## Body

```
In [7]: Piecewise((sin(x)/x, Ne(x, 0)), (1, True))
Out[7]:
⎧sin(x)
⎪──────  for x ≠ 0
⎨  x
⎪
⎩  1     otherwise

In [8]: Piecewise((sin(x)/x, Ne(x, 0)), (1, True)).diff(x)
Out[8]:
⎧cos(x)   sin(x)
⎪────── - ──────  for x ≠ 0
⎪  x         2
⎨           x
⎪
⎪       0         otherwise
⎩

In [9]: Piecewise((sin(x)/x, Ne(x, 0)), (1, True)).diff(x, x)
Out[9]:
⎧          2⋅cos(x)   2⋅sin(x)
⎪-sin(x) - ──────── + ────────
⎪             x           2
⎪                        x
⎨─────────────────────────────  for x ≠ 0
⎪              x
⎪
⎪              0                otherwise
⎩
```

The otherwise case, to be correct, should use a limit for the derivative. The function is `sinc`. The second derivative at 0 should be -1/3:

```
In [10]: limit(sinc(x).diff(x), x, 0)
Out[10]: 0

In [11]: limit(sinc(x).diff(x, x), x, 0)
Out[11]: -1/3
```

