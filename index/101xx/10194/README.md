# 10194: Code printers can't print Sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10194](https://github.com/sympy/sympy/issues/10194) |
| **State** | open |
| **Labels** | `utilities.codegen` |
| **Opened** | 2015-12-04 |
| **Updated** | 2023-03-30 |

## Body

```
In [2]: ccode(Sum(k, (k, 1, n)))
Out[2]: '// Not supported in C:\n// tuple\nSum(k, (k, 1, n))'
```

And similar for `fcode`.

https://github.com/sympy/sympy/pull/9314 may be relevant here. 

