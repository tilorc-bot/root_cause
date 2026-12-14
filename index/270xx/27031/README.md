# 27031: `getO()` does not return a result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27031](https://github.com/sympy/sympy/issues/27031) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2024-09-04 |
| **Updated** | 2026-03-14 |

## Body

As discussed [here](https://github.com/sympy/sympy/pull/26951#issuecomment-2325308011)  the `getO()` is not able to extract order terms from an expression like as follows:
```python3
In [42]: term = (1 + O(x))*exp(x)

In [43]: term.getO() #returns none

```
this basically happens when the an Order term is present in a product it seems.
