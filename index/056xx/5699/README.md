# 5699: Variable definitions do not always work at SymPy Live

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5699](https://github.com/sympy/sympy/issues/5699) |
| **State** | open |
| **Labels** | `Bug`, `SymPy Live`, `imported` |
| **Opened** | 2011-07-24 |
| **Updated** | 2021-11-19 |

## Body

```
I was playing around with the new live extension in the docs, when I found this example from the ODEs that did not work:

>>> genform = g(f(x)/x) + h(f(x)/x)*f(x).diff(x)
>>> genform
Traceback (most recent call last):
  File "<string>", line 1, in <module>
NameError: name 'genform' is not defined
```

Original issue for #5699: http://code.google.com/p/sympy/issues/detail?id=2600
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

