# 13389: And and Or in sympy.plotting.experimental_lambdify don't work correctly with sympy.plotting.intervalmath.interval

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13389](https://github.com/sympy/sympy/issues/13389) |
| **State** | open |
| **Labels** | `plotting`, `utilities.lambdify` |
| **Opened** | 2017-10-03 |
| **Updated** | 2019-02-28 |

## Body

Hey so this is the cause for #13252. Basically, the issue is that the standard python operators `and` and `or` are used on the boolean tuples returned from comparing intervals. So you get something like

```
>>> (False, True) and (True, True)
(True, True)
```

when the result we want should be
```
>>>(False, True) and (True, True)
(False, True)
```
