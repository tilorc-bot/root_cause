# 12932: No refining of variables done when solution is a=-b and a,b are nonnegative

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12932](https://github.com/sympy/sympy/issues/12932) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2017-07-11 |
| **Updated** | 2019-03-06 |

## Body

In the following code

```
>>> a_1, b_1, c_1 = symbols('a_1 b_1 c_1', nonnegative=True)
>>> solve([
...   a_1 + b_1 + c_1 - 1
... , - a_1 + 0.5 * a_1 + 0.5 * c_1 * a_1
... , - b_1 + 0.5 * b_1 + 0.5 * c_1 * b_1
... , - c_1 + 0.5 + 0.5 * c_1
... ],[a_1, b_1, c_1])
```

I receive the solution {a_1 = - b_1, c_1 = 1.0}. While I would expect {a_1 = 0, b_1 = 0, c_1 = 1.0}
