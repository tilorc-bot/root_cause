# 19738: Can't Integrate sqrt(1 - cos(x)^2)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19738](https://github.com/sympy/sympy/issues/19738) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-07-10 |
| **Updated** | 2021-09-12 |

## Body

```python
integrate(sqrt(1 - cos(x)**2), x)
```
never returns.
You get the same result with sqrt(1 ± sin(x)^2).

This however works:
```python
>>> trigsimp(sqrt(1 - sin(x)**2))
sqrt(cos(x)**2)
>>> integrate(_, x)
sqrt(cos(x)**2)*sin(x)/cos(x)
```


I'm not sure but maybe this is related to #15730
