# 20382: `experimental_lambdify` fails for `Integral`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20382](https://github.com/sympy/sympy/issues/20382) |
| **State** | open |
| **Labels** | `plotting`, `utilities.lambdify` |
| **Opened** | 2020-11-04 |
| **Updated** | 2021-01-03 |

## Body

The following univariate function is not recognized as such by SymPy's plot method:

```
In [108]: func=Integral(exp(-t*x**3)*sin(x*t),t)

In [109]: plot(func,(x,0,2))

ValueError: The same variable should be used in all univariate expressions being plotted.

```

This may be because it seems to think that `t` is its own variable.  It's not though, since it serves as a dummy symbol for the integral being plotted.  In reality, there is only one variable `x` in this function.

Note that SymPy finds it hard to evaluate the integrand given above (`integrate`) as it takes a long time to do so.  After the direct issue given here is fixed, it would be nice if SymPy's `plot` method could switch to numerically evaluating integrals like the one given above if it detects that symbolic integration would take a long time; this is acceptable in this case because the result is merely a visual display and so need not be highly accurate.

