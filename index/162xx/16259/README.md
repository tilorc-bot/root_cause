# 16259: Unexpected slowness in simplify and trigsimp

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16259](https://github.com/sympy/sympy/issues/16259) |
| **State** | open |
| **Labels** | `Performance`, `simplify` |
| **Opened** | 2019-03-14 |
| **Updated** | 2019-03-16 |

## Body

I encountered this issue in pygae/galgebra#23 for both Linux and Mac, Python 3, SymPy 1.3. A minimal reproduction script is:

```python
from sympy import *

expr_srepr = "Add(Derivative(Function('B__uv')(Symbol('u', real=True), Symbol('v', real=True), Symbol('z', real=True)), Tuple(Symbol('z', real=True), Integer(1))), Mul(Integer(-1), Pow(Add(Mul(Pow(Add(Mul(Pow(sin(Symbol('v', real=True)), Integer(2)), Pow(cosh(Symbol('u', real=True)), Integer(2))), Mul(Pow(cos(Symbol('v', real=True)), Integer(2)), Pow(sinh(Symbol('u', real=True)), Integer(2)))), Rational(1, 2)), Pow(sin(Symbol('v', real=True)), Integer(2)), Pow(cosh(Symbol('u', real=True)), Integer(2)), Abs(Symbol('a', real=True))), Mul(Pow(Add(Mul(Pow(sin(Symbol('v', real=True)), Integer(2)), Pow(cosh(Symbol('u', real=True)), Integer(2))), Mul(Pow(cos(Symbol('v', real=True)), Integer(2)), Pow(sinh(Symbol('u', real=True)), Integer(2)))), Rational(1, 2)), Pow(cos(Symbol('v', real=True)), Integer(2)), Pow(sinh(Symbol('u', real=True)), Integer(2)), Abs(Symbol('a', real=True)))), Integer(-1)), Function('B__uz')(Symbol('u', real=True), Symbol('v', real=True), Symbol('z', real=True)), sin(Mul(Integer(2), Symbol('v', real=True)))), Mul(Pow(Add(Mul(Pow(Add(Mul(Pow(sin(Symbol('v', real=True)), Integer(2)), Pow(cosh(Symbol('u', real=True)), Integer(2))), Mul(Pow(cos(Symbol('v', real=True)), Integer(2)), Pow(sinh(Symbol('u', real=True)), Integer(2)))), Rational(1, 2)), Pow(sin(Symbol('v', real=True)), Integer(2)), Pow(cosh(Symbol('u', real=True)), Integer(2)), Abs(Symbol('a', real=True))), Mul(Pow(Add(Mul(Pow(sin(Symbol('v', real=True)), Integer(2)), Pow(cosh(Symbol('u', real=True)), Integer(2))), Mul(Pow(cos(Symbol('v', real=True)), Integer(2)), Pow(sinh(Symbol('u', real=True)), Integer(2)))), Rational(1, 2)), Pow(cos(Symbol('v', real=True)), Integer(2)), Pow(sinh(Symbol('u', real=True)), Integer(2)), Abs(Symbol('a', real=True)))), Integer(-1)), Function('B__vz')(Symbol('u', real=True), Symbol('v', real=True), Symbol('z', real=True)), sinh(Mul(Integer(2), Symbol('u', real=True)))), Mul(Integer(-1), Pow(Add(Mul(Pow(Add(Mul(Pow(sin(Symbol('v', real=True)), Integer(2)), Pow(cosh(Symbol('u', real=True)), Integer(2))), Mul(Pow(cos(Symbol('v', real=True)), Integer(2)), Pow(sinh(Symbol('u', real=True)), Integer(2)))), Rational(1, 2)), cos(Mul(Integer(2), Symbol('v', real=True))), Abs(Symbol('a', real=True))), Mul(Integer(-1), Pow(Add(Mul(Pow(sin(Symbol('v', real=True)), Integer(2)), Pow(cosh(Symbol('u', real=True)), Integer(2))), Mul(Pow(cos(Symbol('v', real=True)), Integer(2)), Pow(sinh(Symbol('u', real=True)), Integer(2)))), Rational(1, 2)), cosh(Mul(Integer(2), Symbol('u', real=True))), Abs(Symbol('a', real=True)))), Integer(-1)), Function('B__uz')(Symbol('u', real=True), Symbol('v', real=True), Symbol('z', real=True)), sin(Mul(Integer(2), Symbol('v', real=True)))), Mul(Pow(Add(Mul(Pow(Add(Mul(Pow(sin(Symbol('v', real=True)), Integer(2)), Pow(cosh(Symbol('u', real=True)), Integer(2))), Mul(Pow(cos(Symbol('v', real=True)), Integer(2)), Pow(sinh(Symbol('u', real=True)), Integer(2)))), Rational(1, 2)), cos(Mul(Integer(2), Symbol('v', real=True))), Abs(Symbol('a', real=True))), Mul(Integer(-1), Pow(Add(Mul(Pow(sin(Symbol('v', real=True)), Integer(2)), Pow(cosh(Symbol('u', real=True)), Integer(2))), Mul(Pow(cos(Symbol('v', real=True)), Integer(2)), Pow(sinh(Symbol('u', real=True)), Integer(2)))), Rational(1, 2)), cosh(Mul(Integer(2), Symbol('u', real=True))), Abs(Symbol('a', real=True)))), Integer(-1)), Function('B__vz')(Symbol('u', real=True), Symbol('v', real=True), Symbol('z', real=True)), sinh(Mul(Integer(2), Symbol('u', real=True)))), Mul(Integer(-1), Pow(Add(Mul(Pow(sin(Symbol('v', real=True)), Integer(2)), Pow(cosh(Symbol('u', real=True)), Integer(2))), Mul(Pow(cos(Symbol('v', real=True)), Integer(2)), Pow(sinh(Symbol('u', real=True)), Integer(2)))), Rational(-1, 2)), Pow(Abs(Symbol('a', real=True)), Integer(-1)), Derivative(Function('B__uz')(Symbol('u', real=True), Symbol('v', real=True), Symbol('z', real=True)), Tuple(Symbol('v', real=True), Integer(1)))), Mul(Pow(Add(Mul(Pow(sin(Symbol('v', real=True)), Integer(2)), Pow(cosh(Symbol('u', real=True)), Integer(2))), Mul(Pow(cos(Symbol('v', real=True)), Integer(2)), Pow(sinh(Symbol('u', real=True)), Integer(2)))), Rational(-1, 2)), Pow(Abs(Symbol('a', real=True)), Integer(-1)), Derivative(Function('B__vz')(Symbol('u', real=True), Symbol('v', real=True), Symbol('z', real=True)), Tuple(Symbol('u', real=True), Integer(1)))))"

expr = eval(expr_srepr)

# This takes 16-19s of 100% CPU
trigsimp(simplify(expr))
```

(I can't minimalize the process of generating such formula so I have to use srepr to recreate the SymPy expression.)

I don't know whether this is normal because I read in the doc that simplification could be very costly without proper hinting. But this is not an acceptable performance for a Geometric Algebra symbolic library ( galgebra, which was part of SymPy ) so I raise this issue wondering:

1. Is this a performance issue of SymPy internal?
2. Can the performance be greatly improved by properly using simplify and trigsimp?

Thanks.
