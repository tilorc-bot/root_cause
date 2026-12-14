# 21301: `count_roots` does not work with numbers other than rationals.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21301](https://github.com/sympy/sympy/issues/21301) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2021-04-12 |
| **Updated** | 2021-04-26 |

## Body

```python3
>>> Poly([1, -1], x).count_roots(0, sqrt(2))
>>> Poly([1, -1], x).count_roots(0, pi)
```
raises `CoercionError`
