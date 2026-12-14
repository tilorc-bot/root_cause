# 13253: Integer division object

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13253](https://github.com/sympy/sympy/issues/13253) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2017-09-03 |
| **Updated** | 2018-01-09 |

## Body

Right now we have

```
>>> x//y
floor(x/y)
```

It would be better to return an IntegerDivision object. That way the code printers could print a more useful thing for them, especially for languages that have native integer division. 
