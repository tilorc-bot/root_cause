# 21168: Weird result with chop=True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21168](https://github.com/sympy/sympy/issues/21168) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2021-03-25 |
| **Updated** | 2021-04-03 |

## Body

```
a = Rational('37751345442791/1000000000000000000000000')
b = exp(-24)
(a-b).evalf(n=20, chop=True) # gives 0
a.expand().evalf(n=20, chop=True) - b.expand().evalf(n=20, chop=True) # gives correct non-zero result
```
