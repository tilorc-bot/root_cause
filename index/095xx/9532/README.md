# 9532: `zoo/n` no way to simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9532](https://github.com/sympy/sympy/issues/9532) |
| **State** | open |
| **Labels** | `assumptions`, `simplify` |
| **Opened** | 2015-06-16 |
| **Updated** | 2019-03-25 |

## Body

```
>>> n = Symbol('n', finite=True, real=True)
>>> zoo/n                   # as asmeurer mentioned to me automatic simplification 
zoo/n                          # should not be there, `as that make core slow`
>>> simplify( zoo/n )
zoo/n
>>> ( zoo/n ).doit()
zoo/n
>>> ( zoo/n ).is_finite
False                            # this make sure that atleast output should not be finite
```

There seems to be no way to simplify the expression.

