# 29000: sqrt(x).as_real_imag() is wrong when x is potentially 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29000](https://github.com/sympy/sympy/issues/29000) |
| **State** | open |
| **Labels** | `core`, `functions` |
| **Opened** | 2026-01-24 |
| **Updated** | 2026-02-01 |

## Body

```python
>>> x = symbols('x')
>>> re(sqrt(x)).subs(x, 0)
nan
>>> im(sqrt(x)).subs(x, 0)
nan
>>> sqrt(x).as_real_imag()[0].subs(x, 0)
nan
```

The problem is that `sqrt(x).as_real_imag()` gets evaluated to an expression containing `atan2(im(x), re(x))`, which is nan when x=0.
