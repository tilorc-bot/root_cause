# 31730: solve returns a solution for an inconsistent exponential system

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31730](https://github.com/sympy/sympy/issues/31730) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2026-12-12 |
| **Updated** | 2026-12-12 |

## Body

```pycon
>>> from sympy import exp, solve, symbols
>>> x, y = symbols('x y', real=True)
>>> u = exp(x)
>>> equations = [u - 2, u - 3, y*u]
>>> solve(equations[:2], (x, y), dict=True)
[]
>>> solve(equations, (x, y), dict=True)
[{y: 0}]
```

The first two equations require $\exp(x)=2$ and $\exp(x)=3$ simultaneously. Clearly, adding a third equation cannot make this inconsistent system consistent.

The expected result is `[]`.

The same problem occurs when the contradiction is less explicit.

```pycon
>>> solve([exp(x) - 2, exp(2*x) - 3, y*exp(x)], (x, y), dict=True)
[{y: 0}]
```

Here the first equation implies $\exp(2x)=4$, contradicting the second equation.

### Possible cause

The problem appears to be in [`_solve_system`](https://github.com/sympy/sympy/blob/cc7dcae50a17adb1f71077d52f0c0d68626af1d6/sympy/solvers/solvers.py#L1850-L1937).

In the first example, `_invert` transforms the first two equations into the linear system

```python
x - log(2)
x - log(3)
```

The remaining equation, `y*exp(x)`, is placed in `failed`.

`solve_linear_system` correctly returns `None` because the linear system is inconsistent. This is subsequently converted to an empty list.

```python
result = [result] if result else []
```

However, shortly afterwards, the following code replaces the empty list with a list containing an empty dictionary.

```python
# convert None or [] to [{}]
result = result or [{}]
```

This allows the solver to start again with the remaining equation and obtain `{y: 0}`.

The [final solution check](https://github.com/sympy/sympy/blob/cc7dcae50a17adb1f71077d52f0c0d68626af1d6/sympy/solvers/solvers.py#L2057-L2059) does not reject this candidate because it only rejects solutions for which `checksol` explicitly returns `False`.

```pycon
>>> from sympy import checksol
>>> [checksol(eq, {y: 0}) for eq in equations]
[None, None, True]
```

### Possible approaches to fixing this

It seems desirable to distinguish between a subsystem that has been found to be inconsistent and one for which no solution has yet been computed.

However, returning immediately whenever `solve_linear_system` returns `None` can introduce regressions because `_invert` can itself discard valid solutions.

For example, the following currently works correctly.

```pycon
>>> from sympy import floor, sin
>>> a = symbols('a', positive=True)
>>> p = exp(-a)/2
>>> eqs = [floor(x) - floor(2*x), x - p, sin(x - p)]
>>> solve(eqs, x, dict=True)
[{x: exp(-a)/2}]
```

Since $0<p<1/2$, both floors are zero at $x=p$.

In this case, `_invert` transforms `floor(x) - floor(2*x)` into `x`, making the transformed linear system inconsistent even though the original system has a solution.

Requiring every subsequent solution check to return `True` would also lose this valid solution.

```pycon
>>> checksol(eqs, {x: p}, numerical=False, force=False)
None
```

One possible approach would be to propagate inconsistency only when the transformations used to obtain the subsystem are known to preserve all solutions of the original equations.

Where this cannot be established, could the fallback solver reconsider the original constraints rather than relying on `checksol` to detect inconsistencies in a partial solution?

