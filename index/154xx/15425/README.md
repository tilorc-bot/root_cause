# 15425: Code printing can exceed recursion depth for very deep expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15425](https://github.com/sympy/sympy/issues/15425) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2018-10-24 |
| **Updated** | 2019-01-30 |

## Body

The following code overflows Python's recursion limit and produces an error:

```
import sympy as sy
x = sy.Symbol('x')
expr = x
for i in range(200):
    expr = sy.sin(expr)
print(sy.ccode(expr))
```

I'm not sure if this would be considered a bug in sympy or not, but it's a bit of a pain for me, because I'm using sympy for automatic code generation and need to support cases like this. Is there a possible way to output c code for expressions deeper than Python's recursion depth?
