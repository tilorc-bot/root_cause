# 25715: Better conversion to/from SymPy/SymEngine (or others)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25715](https://github.com/sympy/sympy/issues/25715) |
| **State** | open |
| **Labels** | `SymEngine` |
| **Opened** | 2023-09-21 |
| **Updated** | 2023-09-23 |

## Body

Following on from discussion in gh-25401

CC @isuruf @certik 

Currently both SymPy and SymEngine have sympify functions that can convert each others expressions:
```python
In [9]: import sympy

In [10]: import symengine

In [11]: e = symengine.cos(1)

In [12]: type(e)
Out[12]: symengine.lib.symengine_wrapper.cos

In [13]: sympy.sympify(e)
Out[13]: cos(1)

In [14]: type(sympy.sympify(e))
Out[14]: cos

In [15]: type(sympy.sympify(e)).__module__
Out[15]: 'sympy.functions.elementary.trigonometric'

In [16]: type(symengine.sympify(sympy.cos(1)))
Out[16]: symengine.lib.symengine_wrapper.cos
```
Otherwise though I am not sure what conversion functions there exist to convert between SymPy and SymEngine.

The implicit sympification is useful because it means that you can pass SymEngine expressions into a SymPy function:
```python
In [17]: x = symengine.symbols('x')

In [18]: sympy.solve(symengine.cos(x) - 1, x)
Out[18]: [0, 2⋅π]
```
However the results are returned as SymPy expressions:
```python
In [20]: type(_[0]).__module__
Out[20]: 'sympy.core.numbers'
```
It would be useful to be able to pass a SymEngine expression into a SymPy function and then get a SymEngine expression returned back. The problem is that the `sympify` mechanism only works in one direction.

There could be a decorator for handling this:
```python
@to_sympy
def solve(...):
    # SymEngine expressions converted to SymPy on input
    # and back to SymEngine on output
    ...
```
This would make it easier for someone to use SymPy functions while doing a calculation with SymEngine. Obviously there are lots of details that would need to be worked out to make the `to_sympy` decorator work. I envisage something like:
```python
convert_back, expr_sympy = expr._expression_converter(format='sympy')

# do calculations

return convert_back(result)
```
If we had a systematic way of performing conversions like this then it would also make it easier to use SymEngine in a localised way within SymPy itself because we could use the same mechanism for using SymEngine inside a particular function:
```python
@use_symengine
def diff(expr, x):
    # If SymEngine is installed the inputs are now converted to SymEngine
    # If the inputs were SymPy expressions they will be converted back
    ...
```
Other projects like Sage might also use this conversion mechanism for calling SymPy functions.
