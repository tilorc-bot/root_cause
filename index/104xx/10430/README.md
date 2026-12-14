# 10430: `solveset` has problem handling equations in the form `f(x)*g(x) = 0` for x complex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10430](https://github.com/sympy/sympy/issues/10430) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2016-01-20 |
| **Updated** | 2018-04-16 |

## Body

``` Python
>>> eq = (x-1)*sin(x)
... solveset(eq, x, domain=S.Complexes)
...
{x | x ∊ ℂ ∧ (x - 1)⋅sin(x) = 0}
```

However, if the argument is assumed to be real then the equation can be solved:

``` Python
>>> solveset(eq, x, domain=S.Reals)
{1} ∪ {2⋅n⋅π | n ∊ ℤ} ∪ {2⋅n⋅π + π | n ∊ ℤ}
```

I believe the discrepancy lies in the different implementation of `solveset_complex` and `solveset_real`. When there former is called, the given expressions are always expanded as long as its denominator part does not contain the variable to solve:

``` Python
# solvers/solveset.py
def solveset_complex(f, symbol):
    ...
    if not fraction(f)[1].has(symbol):
        f = expand(f)
    ...
```

Thus after the expansion `f` changes to `x*sin(x) - sin(x)`, losing its product structure. 
However, in the case of `solveset_real` the expansion is carried out only if the expression in question is a rational function, so the product structure is preserved and `solveset_real` can proceed to solve each part of the product:

``` Python
# solvers/solveset.py
def solveset_real(f, symbol):
    ...
    if not symbol in fraction(f)[1].free_symbols and f.is_rational_function():
        f = expand(f)
    ...
```

Could anybody help explain the implementation differences? Simply copying lines from `solveset_real` to `solveset_complex` does break some tests.

