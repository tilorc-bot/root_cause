# 22287: sqrt(Add**2) -> +/-Add

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22287](https://github.com/sympy/sympy/issues/22287) |
| **State** | open |
| **Labels** | `core`, `simplify` |
| **Opened** | 2021-10-15 |
| **Updated** | 2021-10-15 |

## Body

In `test_issue_7638` there is a test
```python
p = var('p', positive=True)
assert sqrt((p - p**2*I)**2) == p - p**2*I
assert sqrt((p**2*I - p)**2) == p**2*I - p
```
In the `sqrt` (or wherever powers collapse/combine like this) we should make the result canonical by returning by prefering the form for which `could_extract_minus_sign` is False. We should not do so at instantiation, however, for powers or else expressions like `a/-a` where `a` is an Add will collapse to -1...which is only true if the denominator is not 0. That's true for `x/x`, too, but it is harder/less desirable to prohibit that than to prohibit the case with `a` from doing the same.
