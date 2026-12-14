# 11033: codegen from IndexedBase: Range is not defined for all indices in: u[k]

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11033](https://github.com/sympy/sympy/issues/11033) |
| **State** | open |
| **Labels** | `codegen`, `utilities.codegen` |
| **Opened** | 2016-04-19 |
| **Updated** | 2020-12-16 |

## Body

(From https://groups.google.com/forum/#!msg/sympy/VtxujWe5Fkc/EZp8aU6DBQAJ.)

From an object like `sin(u[k]) + u0[k]` I would like to get the corresponding C code as a string. Since `k` is a variable, I cannot use `MatrixSymbol`, but there's always `IndexedBase` of course. With

``` python
u = IndexedBase('u')
u0 = IndexedBase('u0')
k = Symbol('k')
y = sin(u[k]) + u0[k]
```

things are looking good, but then

``` python
from sympy.utilities.codegen import codegen
[(c_name, c_code), (h_name, c_header)] = codegen(("f", y), "C")
```

tells you

```
sympy.tensor.indexed.IndexException: 
Range is not defined for all indices in: u[k]
```

I could perhaps go through all `IndexedBase` instances in `y` and `.subs`titute them with a variable with the string `u[k]`, but that feels hackish.

