# 21396: `Pow.as_base_exp` vs `I.as_base_exp`; `(-1)**e -> I**(2*e)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21396](https://github.com/sympy/sympy/issues/21396) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-04-28 |
| **Updated** | 2021-05-19 |

## Body

```python
>>> I.as_base_exp()
(-1, 1/2)
>>> sqrt(I).as_base_exp()
(I, 1/2) <-- could be (-1, 1/4)
```
