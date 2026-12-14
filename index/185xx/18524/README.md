# 18524: Sum over Pow incorrectly gives nan in some cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18524](https://github.com/sympy/sympy/issues/18524) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2020-01-31 |
| **Updated** | 2020-02-02 |

## Body

Let
```
i = Symbol("i", integer=True)
n = Symbol("n", integer=True, nonnegative=True)
x = Symbol("x", real=True)
y = Symbol("y", real=True)
```

Then `Sum(Pow(x, i) * Pow(1 - y, n - i), (i, 1, n - 1)).subs(n, 3).subs(x, 1.).subs(y, 1.).doit()` gives `nan`.
If I change `subs(x, 1.)` to `subs(x, 1)`, it does not give `nan`.
I'm not exactly sure why. Probably some incorrect simplification or rewriting?

