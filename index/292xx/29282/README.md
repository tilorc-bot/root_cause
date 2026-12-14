# 29282: `Example of Custom Printer` snippet doesnt work as described

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29282](https://github.com/sympy/sympy/issues/29282) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-02-28 |
| **Updated** | 2026-03-02 |

## Body

I tried to run example of a custom latex printer from [https://docs.sympy.org/latest/modules/printing.html#example-of-custom-printer](https://docs.sympy.org/latest/modules/printing.html#example-of-custom-printer), but it didnt change anything (using sympy 1.14.0). The output:
```
\frac{\partial^{2}}{\partial y\partial x} f{\left(x,y \right)}
\frac{\partial^{2}}{\partial y\partial x} f{\left(x,y \right)}
```

I believe the problem is in if-clause:
```python
        if not isinstance(type(function), UndefinedFunction) or \
           not all(isinstance(i, Symbol) for i in vars):
            return super()._print_Derivative(expr)
```

Because now `vars` variable is a list of tuples `(Symbol, int)`, so this check always fails. 
