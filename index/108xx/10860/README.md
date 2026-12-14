# 10860: diophantine (and related) return value could use `dict` flag

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10860](https://github.com/sympy/sympy/issues/10860) |
| **State** | open |
| **Labels** | `solvers.diophantine` |
| **Opened** | 2016-03-18 |
| **Updated** | 2019-03-19 |

## Body

It's a little tedious to work with diophantine when the results are ordered in a way that is related to the ordering of the variables that appear in the equations:

```
``diop_linear(eq)``: Returns a tuple containing solutions to the
diophantine equation ``eq``. Values in the tuple is [sic] arranged in the same
order as the sorted variables.
```

if the API was changed, for example, `diop_linear(eq, param=t, **kw)` then the flag `dict=True` could be used to return a dictionary containing the variable: result mapping.

```
>>> diop_solve(2*x + 3*y + 5)
(3*t_0 + 5, -2*t_0 - 5)
>>> dict(zip(ordered((x, y)), _))
{x: 3*t_0 + 5, y: -2*t_0 - 5}
>> diop_solve(2*x + 3*y + 5, dict=True)
{x: 3*t_0 + 5, y: -2*t_0 - 5}
```

