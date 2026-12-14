# 25493: What's the problem with solving factorials?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25493](https://github.com/sympy/sympy/issues/25493) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-08-10 |
| **Updated** | 2023-08-10 |

## Body

```python
n = Symbol('n', integer=True, positive=True)
solve(factorial(n) - 100, n)
```

produces
```
NotImplementedError: 
No algorithms are implemented to solve equation factorial(n) - 100
```
