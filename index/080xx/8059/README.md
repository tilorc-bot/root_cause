# 8059: printing/codegen: ccode and fcode need better bool support

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8059](https://github.com/sympy/sympy/issues/8059) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2014-09-18 |
| **Updated** | 2015-12-31 |

## Body

For example:

```
ccode(True)
fcode(S.true)
```

