# 11653: Solve: Normalize Input (f, *symbols...)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11653](https://github.com/sympy/sympy/issues/11653) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2016-09-26 |
| **Updated** | 2019-03-13 |

## Body

Hi, i think this should be normalized, if we have only eqs we can pass symbols as a list, but if it have a ineq we get an error:

```
>>> solve((y>1), [x])
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib64/python2.7/site-packages/sympy/solvers/solvers.py", line 830, in solve
    return reduce_inequalities(f, symbols=symbols)
  File "/usr/lib64/python2.7/site-packages/sympy/solvers/inequalities.py", line 664, in reduce_inequalities
    symbols = (set(symbols) or gens) & gens
TypeError: unhashable type: 'list'

>>> solve([Eq(x+y, 1), Eq(x-y, 1)], [x, y])
{x: 1, y: 0}
```

Thx. Cya.

