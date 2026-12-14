# 27902: rsolve: Gives 0 for higher order recurrences

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27902](https://github.com/sympy/sympy/issues/27902) |
| **State** | open |
| **Labels** | `solvers.rsolve` |
| **Opened** | 2025-04-06 |
| **Updated** | 2025-04-11 |

## Body

`rsolve(y(n+5) + 6 * y(n+2) - y(n+1) -  y(n), y(n))` gives `0`, which is clearly wrong (homogeneous).

All three are homogeneous,
```python
In [16]: rsolve(n*y(n+1) - n* y(n), y(n)) # first-order with variable coefficients
Out[16]: C₀

In [17]: rsolve(y(n+2) - n*y(n+1) - y(n), y(n)) # second-order with variable coefficients
Out[17]: 0

In [18]: rsolve(y(n+5) + 6 * y(n+2) - y(n+1) -  y(n), y(n)) # 5th order with constant coefficients
Out[18]: 0
```
For both Cell 17 & 18, I get the wrong result.

```python
In [3]: %time rsolve(y(n+4) + 6 * y(n+2) - y(n+1) -  y(n), y(n))
CPU times: user 21min 33s, sys: 8.83 s, total: 21min 42s
Wall time: 22min 13s

```
which is way too long.
But this could be equivalently solved using `solve` function (by taking the fact that it is **homogeneous** with constant coefficients)

```python
Add(*[
    symbols("C%d" % i) * (val**n) for i, val in enumerate(solve(y))
])
```
right?
 _Originally posted by @Harikrishna-Srinivasan in [#27901](https://github.com/sympy/sympy/issues/27901#issuecomment-2781417244)_
