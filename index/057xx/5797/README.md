# 5797: Should Tuple parse generators?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5797](https://github.com/sympy/sympy/issues/5797) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2011-09-22 |
| **Updated** | 2021-11-19 |

## Body

I'd like to be able to do
```
Tuple(i for i in range(10))
```
This currently raises SympifyError: "could not parse u'<generator object <genexpr> at 0x1050aee60>'".  Could we allow generators in Tuple without having nested Tuple type problems like were discussed in issue 5505 .

Original issue for #5797: http://code.google.com/p/sympy/issues/detail?id=2698
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5505
Original owner: https://code.google.com/u/asmeurer@gmail.com/

