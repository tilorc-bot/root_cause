# 17785: sympify() doesn't call _sympy_ on objects created from strings

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17785](https://github.com/sympy/sympy/issues/17785) |
| **State** | open |
| **Labels** | `core.sympify` |
| **Opened** | 2019-10-23 |
| **Updated** | 2021-05-12 |

## Body

See https://stackoverflow.com/questions/58521891/sympy-reducing-custom-function-as-string-with-sympify/58530435#58530435 for the original report. Here is an example

```py
>>> class Test:
...     def _sympy_(self):
...         return Integer(1)
>>> sympify("Test()", {"Test": Test})
<__main__.Test object at 0x7f5d4ce57828>
>>> sympify(Test(), {"Test": Test})
1
>>> sympify(sympify("Test()", {"Test": Test}))
1
```

sympify() should be idempotent, so if an object returned from parsing a string isn't a sympy object, it makes sense to run through at least the `_sympy_` check again. 
