# 19129: should bound symbols gain limit assumptions at instantiation?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19129](https://github.com/sympy/sympy/issues/19129) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2020-04-16 |
| **Updated** | 2020-04-20 |

## Body

I noticed that the condition `k >= 1` is unevaluated in the first case:
```python
>>> var('k',positive=True)
k
>>> Sum(Piecewise((1, k >= 1), (0, True)), (k, 1, 10))
Sum(Piecewise((1, k >= 1), (0, True)), (k, 1, 10))
```
but not in this case -- even though the context of the `Sum` warrants the change:
```python
>>> var('k',positive=True, integer=True)
k
>>> Sum(Piecewise((1, k >= 1), (0, True)), (k, 1, 10))
Sum(1, (k, 1, 10))
```
Inheritance of the attributes of the range is only done during `doit`. Would it make sense to do so at instantiation if evaluate is not False? Instantiation could happen in two steps: `obj.xreplace({bound:bound_with_assumptions}).xreplace({bound_with_assumptions: bound})`. The first step would allow anything to evaluate based on assumptions; the second step would allow the user to still access that symbol.

