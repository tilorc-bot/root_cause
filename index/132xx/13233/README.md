# 13233: What should rewrite return when result depends on argument(s)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13233](https://github.com/sympy/sympy/issues/13233) |
| **State** | open |
| **Labels** | `core`, `functions` |
| **Opened** | 2017-09-01 |
| **Updated** | 2019-02-28 |

## Body

What should func.rewrite(other func) should return when expression in terms of 'other func' differs depending on argument(s)?

For example, FallingFactorial and RisingFactorial can be rewritten in terms of gamma function as gamma(x+1)/gamma(x-n+1) and gamma(x+n)/gamma(x), respectively.(hereinafter general case)

However, as gamma function is not defined for non-positive integers, this is not valid if argument(s) of gamma functions are non-positive integers and it is defined by limit(analytical continuation), identities, or recurrence relations.(hereinafter special case)

1.
```python
return general
```

2.
```python
if special conditions met:
    return special
else:
    return general
```

3.
```python
if special conditions met:
    return special
elif special conditions not met:
    return general
else: # cannot determine
    return None # or Piecewise if supported
```
