# 30641: Can mrv() handle functions with multiple varying arguments?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30641](https://github.com/sympy/sympy/issues/30641) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-01 |
| **Updated** | 2026-10-01 |

## Body

The generic Function branch in `mrv()` raises `NotImplementedError` when more than one argument has a non-empty MRV set. For example, on commit `2d283a82`:

```python
from sympy import Symbol, exp, erf2, limit, oo

x = Symbol('x', positive=True)
limit(exp(x)*erf2(exp(-x), 2*exp(-x)), x, oo)
```

This raises:

```
NotImplementedError: MRV set computation for functions in several variables not implemented.
```

The expected limit is `2/sqrt(pi)`, since `erf2(t, 2*t)` has leading term `2*t/sqrt(pi)` near zero.

Add and Mul already use `mrv_max1()` to merge MRV sets and reconcile dummy substitutions. Would it make sense to use the same machinery across function arguments, carrying the rewritten arguments in a `Tuple` and rebuilding the function afterward?

What I'm unsure about is whether this would preserve the assumptions of the existing Function fallback. Consistent substitutions are one part of it, but the outer function still needs suitable series support.

Are there known cases where this approach would give an incorrect result, or particular cases that should be tested before attempting a patch?

Related: #5415 contains historical examples of this restriction, and the series example in #26096 still encounters it. 
