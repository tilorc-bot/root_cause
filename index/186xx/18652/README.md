# 18652: Reduction of n derivative e.g., in integrals of Hermite polynomials using SymPy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18652](https://github.com/sympy/sympy/issues/18652) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-02-13 |
| **Updated** | 2020-05-29 |

## Body

*SymPy* Version: 1.5.1 (Debian _sid_)

Question first posted on [stackexchange](https://stackoverflow.com/questions/29824790/how-to-check-the-current-version-of-sympy-and-upgrade-to-latest)

I'm trying to get _SymPy_ to reduce expressions with the _n_'th derivative where _n_ is a symbol, not a value.   However, _SymPy_ seems to insist on the order of differentiation be fixed for reduction to work.

Suppose you want to show that that the Hermite polynomials given by 

![formula](https://render.githubusercontent.com/render/math?math=$H_n(x)=(-1)^ne^{x^2}\frac{d^n}{dx^n}e^{-x^2}$)

and we want to show that these are orthogonal on ![formula](https://render.githubusercontent.com/render/math?math=\mathbb{R}) with the inner product defined by 

![formula](https://render.githubusercontent.com/render/math?mode=display&math=$\langle%20f,g\rangle=\int_{-\infty}^{\infty}dx\,f(x)g(x)e^{-x^2}$)

That is, we need to show that 

![formula](https://render.githubusercontent.com/render/math?math=$\langle%20H_k,H_l\rangle=\begin{cases}0%26k\neq%20l%5c%5c1%26k=1\end{cases}$)

To do this in _SymPy_, I do the following 

```python
>>> from sympy import *
>>> x = symbols('x',real=True)
>>> n, k, l = symbols('n k l',integer=True,negative=False)
>>> HN = (-1)**n*exp(x**2)*Derivative(exp(-x**2),(x,n)) 
```

One can evaluate this for various _n_ and get the correct expansion, for example 

```python
>>> [HN.subs(n,nn).doit() for nn in range(5)] 
[1, 2*x, 4*x**2 - 2, -4*x*(3 - 2*x**2), 16*x**4 - 48*x**2 + 12]
``` 
When evaluating the inner product of _H<sub>k</sub>_ with _H<sub>l</sub>_ , however, it fails 

```python 
>>> integrate(HN.subs(n,k)*HN.subs(n,l)*exp(-x**2),(x,-oo,oo))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib/python3/dist-packages/sympy/integrals/integrals.py", line 1522, in integrate
    return integral.doit(**doit_flags)
  File "/usr/lib/python3/dist-packages/sympy/integrals/integrals.py", line 559, in doit
    ret = try_meijerg(function, xab)
  File "/usr/lib/python3/dist-packages/sympy/integrals/integrals.py", line 531, in try_meijerg
    res = meijerint_definite(function, x, a, b)
  File "/usr/lib/python3/dist-packages/sympy/integrals/meijerint.py", line 1788, in meijerint_definite
    innermost = _find_splitting_points(f, x)
  File "/usr/lib/python3/dist-packages/sympy/integrals/meijerint.py", line 406, in _find_splitting_points
    compute_innermost(expr, innermost)
  File "/usr/lib/python3/dist-packages/sympy/integrals/meijerint.py", line 397, in compute_innermost
    m = expr.match(p*x + q)
  File "/usr/lib/python3/dist-packages/sympy/core/basic.py", line 1663, in match
    return pattern.matches(self, old=old)
  File "/usr/lib/python3/dist-packages/sympy/core/add.py", line 417, in matches
    return AssocOp._matches_commutative(self, expr, repl_dict, old)
  File "/usr/lib/python3/dist-packages/sympy/core/operations.py", line 259, in _matches_commutative
    expr = collect(expr, free)
  File "/usr/lib/python3/dist-packages/sympy/simplify/radsimp.py", line 338, in collect
    for term in expr.args])
  File "/usr/lib/python3/dist-packages/sympy/simplify/radsimp.py", line 338, in <listcomp>
    for term in expr.args])
  File "/usr/lib/python3/dist-packages/sympy/simplify/radsimp.py", line 363, in collect
    terms = [parse_term(i) for i in args]
  File "/usr/lib/python3/dist-packages/sympy/simplify/radsimp.py", line 363, in <listcomp>
    terms = [parse_term(i) for i in args]
  File "/usr/lib/python3/dist-packages/sympy/simplify/radsimp.py", line 253, in parse_term
    sexpr, deriv = parse_derivative(expr)
  File "/usr/lib/python3/dist-packages/sympy/simplify/radsimp.py", line 191, in parse_derivative
    expr, sym, order = deriv.expr, deriv.variables[0], 1
  File "/usr/lib/python3/dist-packages/sympy/core/function.py", line 1668, in variables
    _wrt_variables.'''))
TypeError: 
Cannot give expansion for symbolic count. If you just want a list of
all variables of differentiation, use _wrt_variables.
```
The culprit, as far as I can tell, is that when the `Derivative(exp(-x**2),(x,n))` is reduced, the code underneath (`sympy.simplify.radsimp.parse_derivative`) sees `(x,n)` as free symbols and fails to recognize that `x` is the variable and `n` is a free symbol. 

The question is then 

_Am I doing something wrong?  Is this kind of reduction possible with *SymPy*?_  

BTW, it doesn't work with the predefined special function _hermite_ either.   That is, 

```python
>>> integrate(hermite(k,x)*hermite(l,x)*exp(-x**2),(x,-oo,oo))
Integral(exp(-x**2)*hermite(k, x)*hermite(l, x), (x, -oo, oo))
```
does not give a scaled Kronecker delta.

Thanks
