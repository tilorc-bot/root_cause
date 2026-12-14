# 24081: [feat] fixed-point forms

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24081](https://github.com/sympy/sympy/issues/24081) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2022-09-22 |
| **Updated** | 2024-02-02 |

## Body

Should something like the following be added to the `solvers`? Discussed [here](https://stackoverflow.com/a/73818901/1089161) and [here](https://stackoverflow.com/a/77928578/1089161).
```python
def fixedpoint_Eqs(eq, x=None):
    """rearrange to give eq in form x = g(x)"""
    f = eq.free_symbols
    fp = []
    if x is None:
        assert len(f) == 1, 'must specify x in this case'
        x = list(f)[0]
    Xeq = eq.replace(lambda _:_ == x, lambda _:Dummy())
    X = Xeq.free_symbols - f
    reps = {xi: x for xi in X}
    for xi in X:
        try:
            g = solve(Xeq, xi, dict=True)
            if len(g) != 1:
                raise NotImplementedError
            fp.append(Eq(x, g[0][xi].xreplace(reps)))
        except NotImplementedError:
            pass
    return fp

>>> for i in fixedpoint_Eqs(x+exp(x)+1/x-5): print(i)
Eq(x, -1/(x + exp(x) - 5))
Eq(x, -exp(x) + 5 - 1/x)
Eq(x, log(-x + 5 - 1/x))

```
