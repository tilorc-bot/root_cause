# 23518: Integer comparison

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23518](https://github.com/sympy/sympy/issues/23518) |
| **State** | open |
| **Labels** | `solvers.inequalities` |
| **Opened** | 2022-05-19 |
| **Updated** | 2022-10-26 |

## Body

Running the following code I expect the result of statement 5 to be True:
```python
In [3]: M = sp.Symbol('M', positive=True, integer=True)

In [4]: N = sp.Symbol('N', positive=True, integer=True)

In [5]: M*N >= N
Out[5]: M*N >= N
```

This doesn't work as well, but `ask` is said to be WIP:
```python
In [12]: sp.ask(sp.Q.nonnegative(M*N - N))
```

Which assumption am I missing on the symbols?
