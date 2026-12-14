# 19232: Symbol incorrectly parsed in implicit multiplication

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19232](https://github.com/sympy/sympy/issues/19232) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2020-04-30 |
| **Updated** | 2020-05-03 |

## Body

When I apply `parse_expr` to the string "x(1+x)", the first symbol `x` is not correctly parsed (SymPy version : 1.5.1)

Here is the full piece of code.
```
from sympy import var, srepr
from sympy.parsing.sympy_parser import parse_expr
from sympy.parsing.sympy_parser import standard_transformations, implicit_multiplication

transformations = standard_transformations + (implicit_multiplication,)
var('x', real=True)
local_dict = {'x': x}

expr = parse_expr("x(1+x)", local_dict=local_dict, transformations=transformations)
print(srepr(expr))
```
Output:
```
Mul(Symbol('x'), Add(Symbol('x', real=True), Integer(1)))
```
When the multiplication is made explicit, the parsing is correct.

```
expr = parse_expr("x*(1+x)", local_dict=local_dict, transformations=transformations)
print(srepr(expr))
```
Output:
```
Mul(Symbol('x', real=True), Add(Symbol('x', real=True), Integer(1)))
```
