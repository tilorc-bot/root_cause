# 22221: sympy.diff no longer handles symengine.Max

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22221](https://github.com/sympy/sympy/issues/22221) |
| **State** | open |
| **Labels** | `SymEngine` |
| **Opened** | 2021-10-04 |
| **Updated** | 2021-10-04 |

## Body

Taking the derivative of `symengine.Max` no longer returns `Heaviside`.

In SymPy version 1.3, you could  take derivatives of `symengine.Max` using `sympy.diff`:
```python3
expr = symengine.Max(sympy.symbols('x'), sympy.symbols('y'))
sympy.diff(expr, sympy.symbols('x')) # Returns Heaviside(x - y)
```

In version 1.4 this interoperability stopped working; from my testing it also does not work in 1.8 or 1.9rc1.
```python3
expr = symengine.Max(sympy.symbols('x'), sympy.symbols('y'))
sympy.diff(expr, sympy.symbols('x')) # Returns Derivative(max(x, y), x)

expr = sympy.Max(sympy.symbols('x'), sympy.symbols('y'))
sympy.diff(expr, sympy.symbols('x')) # Returns Heaviside(x - y)
```

One great thing about SymPy is the interoperability with SymEngine. SymEngine is super fast for supported operations, and SymPy can be used as a fall-back for more general expressions.

It would be nice to restore the interaction so that users don't have to re-construct SymEngine expressions in SymPy in order to use both libraries. 
