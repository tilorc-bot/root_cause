# 6150: sympify string forms of lambda

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6150](https://github.com/sympy/sympy/issues/6150) |
| **State** | open |
| **Labels** | `Bug`, `Needs Review`, `imported`, `parsing` |
| **Opened** | 2012-02-10 |
| **Updated** | 2021-11-19 |

## Body

```
In [1]: sympify("lambda x: x")
---------------------------------------------------------------------------
SympifyError                              Traceback (most recent call last)
/Users/aaronmeurer/Documents/Python/sympy/sympy/<ipython-input-1-8c26034610e6> in <module>()
----> 1 sympify("lambda x: x")

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/sympify.py in sympify(a, locals, convert_xor, strict, rational)
    160         expr = parse_expr(a, locals or {}, rational, convert_xor)
    161     except (TokenError, SyntaxError):
--> 162         raise SympifyError('could not parse %r' % a)
    163 
    164     return expr

SympifyError: SympifyError: "could not parse u'lambda x: x'"

This should return Lambda(x, x).
```

Original issue for #6150: http://code.google.com/p/sympy/issues/detail?id=3051
Original author: https://code.google.com/u/asmeurer@gmail.com/

