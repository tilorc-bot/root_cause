# 21026: 'solve' function lost an answer?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21026](https://github.com/sympy/sympy/issues/21026) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2021-03-03 |
| **Updated** | 2021-03-25 |

## Body

```python
In [1]: eq=(2-x)**(1/S(3))+sqrt(x-1)-1

In [2]: eq
Out[2]:
3 _______     _______
╲╱ 2 - x  + ╲╱ x - 1  - 1

In [3]: solve(eq)
Out[3]: [1, 2]
```

why another answer x=10 is lost?
is this a bug or I lost something?

'solveset' is similar lost answer 10.
