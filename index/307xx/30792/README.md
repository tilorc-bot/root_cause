# 30792: Output form of `nonlinsolve([(x**2 - 1)/(x - 1) - x - 1, y - 1], [x, y])`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30792](https://github.com/sympy/sympy/issues/30792) |
| **State** | open |
| **Labels** | `solvers.nonlinsolve` |
| **Opened** | 2026-10-21 |
| **Updated** | 2026-12-09 |

## Body

Follow-up to #30521, #30522 and #30540.

sympy commit hash: ee053c66194e56e8cbc6b8ca41edd420e8531adc (current master)

Now we have

```python
In [1]: x, y = symbols('x y', real=True)

In [2]: nonlinsolve([(x**2 - 1)/(x - 1) - x - 1, y - 1], [x, y])
Out[2]: {({x} \ {1}, 1)}
```

Would the following be a more appropriate output?

```python
ProductSet(S.Reals - FiniteSet(1), FiniteSet(1))
```

